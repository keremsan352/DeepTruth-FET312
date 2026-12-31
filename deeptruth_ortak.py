"""DeepTruth ortak araçları: tohum, veri, tahmin, metrikler, sonuç kaydı.
Etiket kuralı: hedef = 1 -> sahte (pozitif sınıf), hedef = 0 -> gerçek.
"""
import os
import random

import numpy as np
import pandas as pd
import torch
from PIL import Image
from sklearn.metrics import accuracy_score, f1_score, recall_score, roc_auc_score
from torch.utils.data import DataLoader, Dataset
from torchvision import transforms

# ---------------- Sabitler ----------------
GORUNTU_BOYUTU = 128
IMAGENET_ORT = [0.485, 0.456, 0.406]
IMAGENET_SS = [0.229, 0.224, 0.225]
ESIK = 0.5
SONUC_SUTUNLARI = [
    "model", "veri_orani", "tohum", "kume",
    "dogruluk", "makro_f1", "roc_auc", "sahte_duyarlilik", "hata_sayisi",
    "epoch", "sure_sn",
]


# ---------------- Tohum ----------------
def tohum_sabitle(tohum):
    random.seed(tohum)
    np.random.seed(tohum)
    torch.manual_seed(tohum)
    torch.cuda.manual_seed_all(tohum)
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False


# ---------------- Dönüşümler ----------------
def donusum_olustur(egitim_mi, yatay_cevirme=False):
    adimlar = [transforms.Resize((GORUNTU_BOYUTU, GORUNTU_BOYUTU))]
    if egitim_mi and yatay_cevirme:
        adimlar.append(transforms.RandomHorizontalFlip(p=0.5))
    adimlar.append(transforms.ToTensor())
    adimlar.append(transforms.Normalize(IMAGENET_ORT, IMAGENET_SS))
    return transforms.Compose(adimlar)


# ---------------- Dataset ----------------
class YuzVeriKumesi(Dataset):
    def __init__(self, liste_csv, goruntu_kok, donusum):
        tablo = pd.read_csv(liste_csv)
        self.yollar = tablo["path"].tolist()
        self.etiketler = tablo["hedef"].tolist()
        self.goruntu_kok = goruntu_kok
        self.donusum = donusum

    def __len__(self):
        return len(self.yollar)

    def __getitem__(self, i):
        tam_yol = os.path.join(self.goruntu_kok, self.yollar[i])
        goruntu = Image.open(tam_yol).convert("RGB")
        return self.donusum(goruntu), self.etiketler[i]


# ---------------- DataLoader ----------------
def isci_tohumla(isci_no):
    isci_tohumu = torch.initial_seed() % 2**32
    np.random.seed(isci_tohumu)
    random.seed(isci_tohumu)


def yukleyici_olustur(veri, egitim_mi, tohum, paket_boyutu=64, isci_sayisi=2):
    uretec = torch.Generator()
    uretec.manual_seed(tohum)
    return DataLoader(
        veri,
        batch_size=paket_boyutu,
        shuffle=egitim_mi,
        num_workers=isci_sayisi,
        generator=uretec,
        worker_init_fn=isci_tohumla,
        pin_memory=torch.cuda.is_available(),
    )


# ---------------- Tahmin ----------------
@torch.no_grad()
def tahmin_et(model, yukleyici, cihaz):
    model.eval()
    tum_etiketler, tum_olasiliklar = [], []
    for x, y in yukleyici:
        cikti = model(x.to(cihaz))
        tum_olasiliklar.append(torch.softmax(cikti, dim=1)[:, 1].cpu())
        tum_etiketler.append(y)
    return torch.cat(tum_etiketler).numpy(), torch.cat(tum_olasiliklar).numpy()


# ---------------- Metrikler ----------------
def metrikleri_hesapla(y_gercek, p_sahte, esik=ESIK):
    y_tahmin = (p_sahte >= esik).astype(int)
    return {
        "dogruluk":         float(accuracy_score(y_gercek, y_tahmin)),
        "makro_f1":         float(f1_score(y_gercek, y_tahmin, average="macro")),
        "roc_auc":          float(roc_auc_score(y_gercek, p_sahte)),
        "sahte_duyarlilik": float(recall_score(y_gercek, y_tahmin, pos_label=1)),
        "hata_sayisi":      int((y_tahmin != y_gercek).sum()),
    }


# ---------------- Sonuç kaydı ----------------
def sonucu_kaydet(csv_yolu, satir):
    eksik = set(SONUC_SUTUNLARI) - set(satir)
    if eksik:
        raise ValueError(f"Eksik sütun(lar): {sorted(eksik)}")
    tablo = pd.DataFrame([satir])[SONUC_SUTUNLARI]
    tablo.to_csv(csv_yolu, mode="a", header=not os.path.exists(csv_yolu), index=False)
