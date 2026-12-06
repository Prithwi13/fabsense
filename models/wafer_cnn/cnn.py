"""Small CNN for 64x64 wafer maps (PRD D-3).

Input: 3-channel ONE-HOT of the map (no die / good / fail). Why: 0/1/2 are categories, not
brightness; one-hot stops the network treating 'fail' as '2x good'.
Architecture: 4 conv blocks (32-64-128-128), global average pooling -> 128-d embedding -> 9 classes.
Global average pooling makes the classifier care about WHAT shape is present more than exactly
where, which suits Loc/Scratch (their position varies; EDA heatmaps showed their mean map is
almost flat). The 128-d embedding is reused for similar-wafer search.
"""
import torch
import torch.nn as nn
import torch.nn.functional as F


def block(cin, cout):
    return nn.Sequential(nn.Conv2d(cin, cout, 3, padding=1, bias=False), nn.BatchNorm2d(cout), nn.ReLU(inplace=True),
                         nn.Conv2d(cout, cout, 3, padding=1, bias=False), nn.BatchNorm2d(cout), nn.ReLU(inplace=True),
                         nn.MaxPool2d(2))


class WaferCNN(nn.Module):
    def __init__(self, n_classes=9, emb=128):
        super().__init__()
        self.features = nn.Sequential(block(3, 32), block(32, 64), block(64, 128), block(128, emb))
        self.drop = nn.Dropout(0.3)
        self.head = nn.Linear(emb, n_classes)

    def embed(self, x):
        return self.features(x).mean((2, 3))

    def forward(self, x):
        return self.head(self.drop(self.embed(x)))


def one_hot(maps_u8: torch.Tensor) -> torch.Tensor:
    """(B,64,64) uint8 in {0,1,2} -> (B,3,64,64) float."""
    return F.one_hot(maps_u8.long(), 3).permute(0, 3, 1, 2).float().contiguous()


def dihedral(x: torch.Tensor) -> torch.Tensor:
    """Random rotation by 0/90/180/270 + optional flip, per sample.
    Physically valid: a wafer is circular, so a rotated Scratch is still a Scratch."""
    k = torch.randint(0, 8, (x.shape[0],), device=x.device)
    out = x.clone()
    for t in range(8):
        m = k == t
        if m.any():
            y = torch.rot90(x[m], t % 4, dims=(2, 3))
            out[m] = torch.flip(y, dims=(3,)) if t >= 4 else y
    return out.contiguous()
