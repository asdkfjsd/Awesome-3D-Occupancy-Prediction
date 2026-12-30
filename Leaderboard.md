# Occupancy leaderboard

[Catalogue](README.md) · [Research problems](Research_Problems.md) · [Data](data/benchmarks.json)

Each row describes one configuration. Scores are percentages. Follow the source link for the exact protocol. A dash means no matching value was verified. FPS depends on the hardware and implementation.

**mIoU** measures semantic overlap on voxels. **[RayIoU](https://arxiv.org/abs/2312.17118)** measures semantic agreement at the first occupied surface along a ray, averaged over 1, 2 and 4 m tolerances.

**Train mask** refers to camera visibility during training. Pseudo denotes a self-generated mask, No GT means no ground-truth visibility mask, and ? means unconfirmed. Evaluation visibility can differ. The 15-class group excludes *others* and *other flat*.

Within each group, rows with RayIoU are sorted by RayIoU. Rows reporting only mIoU follow in descending mIoU order. Supervision, frame counts (F) and training epochs (ep) vary. Do not compare ranks across groups.

## Occ3D-nuScenes val · 17 classes · C · Train mask No

| Configuration | Backbone | Image H×W | mIoU | RayIoU | FPS | Hardware | Source |
|---|---|---|---|---|---|---|---|
| ALOcc-3D | Intern-T | 256×704 | 40 | 45.9 | 5.9 | RTX 4090 | [Table 2](https://arxiv.org/html/2411.07725) |
| RayLift | ResNet-50 | 256×704 | 39.2 | 45.4 | 5.2 | A100 | [Table 1](https://arxiv.org/html/2612.26376v1#S4.T1) |
| ALOcc-2D | Intern-T | 256×704 | 39.1 | 44.9 | 8.8 | RTX 4090 | [Table 2](https://arxiv.org/html/2411.07725) |
| ALOcc-3D | ResNet-50 | 256×704 | 38 | 43.7 | 6.0 | RTX 4090 | [Table 2](https://arxiv.org/html/2411.07725) |
| FMOcc (2F, 24ep) | ResNet-50 | 256×704 | 39.8 | 43.1 | — | — | [Table I](https://arxiv.org/html/2507.02250v2#S3.T1) |
| ALOcc-2D | ResNet-50 | 256×704 | 37.4 | 43 | 8.2 | RTX 4090 | [Table 2](https://arxiv.org/html/2411.07725) |
| ALOcc-2D-mini | Intern-T | 256×704 | 35.9 | 42.4 | 16.6 | RTX 4090 | [Table 2](https://arxiv.org/html/2411.07725) |
| STCOcc (16F) | ResNet-50 | 512×1408 | — | 42.1 | — | — | [Table 1](https://openaccess.thecvf.com/content/CVPR2025/papers/Liao_STCOcc_Sparse_Spatial-Temporal_Cascade_Renovation_for_3D_Occupancy_and_Scene_CVPR_2025_paper.pdf) |
| STCOcc (16F) | ResNet-50 | 256×704 | — | 41.7 | — | — | [Table 1](https://openaccess.thecvf.com/content/CVPR2025/papers/Liao_STCOcc_Sparse_Spatial-Temporal_Cascade_Renovation_for_3D_Occupancy_and_Scene_CVPR_2025_paper.pdf) |
| OPUS-L (8F) | ResNet-50 | 256×704 | 36.2 | 41.2 | 7.2 | A100 | [Table 1](https://proceedings.neurips.cc/paper_files/paper/2024/file/d8ca28a32c05cd3b9b0940e43720f31b-Paper-Conference.pdf) |
| COTR · STCOcc retrain | ResNet-50 | 256×704 | — | 41 | — | — | [Table 1](https://openaccess.thecvf.com/content/CVPR2025/papers/Liao_STCOcc_Sparse_Spatial-Temporal_Cascade_Renovation_for_3D_Occupancy_and_Scene_CVPR_2025_paper.pdf) |
| OPUS-M (8F) | ResNet-50 | 256×704 | 35.6 | 40.3 | 13.4 | A100 | [Table 1](https://proceedings.neurips.cc/paper_files/paper/2024/file/d8ca28a32c05cd3b9b0940e43720f31b-Paper-Conference.pdf) |
| ALOcc-2D-mini | ResNet-50 | 256×704 | 33.4 | 39.3 | 30.5 | RTX 4090 | [Table 2](https://arxiv.org/html/2411.07725) |
| OPUS-S (8F) | ResNet-50 | 256×704 | 34.2 | 39.1 | 20.7 | A100 | [Table 1](https://proceedings.neurips.cc/paper_files/paper/2024/file/d8ca28a32c05cd3b9b0940e43720f31b-Paper-Conference.pdf) |
| OPUS-T (8F) | ResNet-50 | 256×704 | 33.2 | 38.4 | 22.4 | A100 | [Table 1](https://proceedings.neurips.cc/paper_files/paper/2024/file/d8ca28a32c05cd3b9b0940e43720f31b-Paper-Conference.pdf) |
| SparseOcc (16F, 48ep) | ResNet-50 | 256×704 | 30.9 | 36.1 | — | — | [Table 1](https://arxiv.org/pdf/2312.17118) |
| SparseOcc (16F, 24ep) | ResNet-50 | 256×704 | 30.6 | 35.1 | — | — | [Table 1](https://arxiv.org/pdf/2312.17118) |
| SparseOcc (8F, 24ep) | ResNet-50 | 256×704 | 30.1 | 34 | — | — | [Table 1](https://arxiv.org/pdf/2312.17118) |

## Occ3D-nuScenes val · 17 classes · C · Train mask Yes

| Configuration | Backbone | Image H×W | mIoU | RayIoU | FPS | Hardware | Source |
|---|---|---|---|---|---|---|---|
| FMOcc (2F, 24ep) | ResNet-50 | 256×704 | 47.9 | 46.5 | — | — | [Table I](https://arxiv.org/html/2507.02250v2#S3.T1) |
| BEVFormer 4F · SparseOcc eval | ResNet-101 | 900×1600 | 39.2 | 32.4 | — | — | [Table 1](https://arxiv.org/pdf/2312.17118) |
| RayLift | ResNet-50 | 256×704 | 46.2 | — | 5.2 | A100 | [Table 7](https://arxiv.org/html/2612.26376v1#A4.T7) |
| Dr.Occ + COTR | ResNet-50 | 256×704 | 44.1 | — | — | — | [Table 1](https://arxiv.org/abs/2603.01007) |
| StreamOcc (Moon) · visible mask | ResNet-50 | 256×704 | 41.9 | — | — | — | [Table 1](https://arxiv.org/abs/2503.22087) |

## Occ3D-nuScenes val · 17 classes · C · Train mask ?

| Configuration | Backbone | Image H×W | mIoU | RayIoU | FPS | Hardware | Source |
|---|---|---|---|---|---|---|---|
| PaDO 8F 48ep · semantic | ResNet-50 | 256×704 | 37.1 | 43.3 | 8.3 | RTX 4090 | [Table 2](https://arxiv.org/html/2612.16394v1#Sx4.T2) |
| StreamOcc (Moon) · no-mask table | ResNet-50 | 256×704 | — | 41.1 | — | — | [Table 3](https://arxiv.org/html/2503.22087) |
| PreWorld + pretraining | Swin-B | 512×1408 | 34.69 | 38.7 | — | — | [Tables 1, 8](https://proceedings.iclr.cc/paper_files/paper/2025/file/9c979c7a7bcc6a791c3b492697f97e1e-Paper-Conference.pdf) |
| FlowAD + SparseOcc | ResNet-50 | — | — | 38.4 | — | — | [Table 3](https://arxiv.org/pdf/2603.13399) |
| PreWorld w/o pretraining | Swin-B | 512×1408 | 33.95 | 36.4 | — | — | [Tables 1, 8](https://proceedings.iclr.cc/paper_files/paper/2025/file/9c979c7a7bcc6a791c3b492697f97e1e-Paper-Conference.pdf) |
| RenderOcc · SparseOcc eval | Swin-B | 512×1408 | 24.4 | 19.5 | — | — | [Table 1](https://arxiv.org/pdf/2312.17118) |
| FDR-Occ +1F | ResNet-50 | 256×704 | 42.2 | — | — | — | [Table 2](https://arxiv.org/abs/2607.03822) |
| FDR-Occ single frame | ResNet-50 | 256×704 | 41.2 | — | — | — | [Table 2](https://arxiv.org/abs/2607.03822) |
| CausalOcc + ALOcc | ResNet-50 | 256×704 | 40.9 | — | — | — | [Table 3](https://arxiv.org/abs/2509.08388) |

## Occ3D-nuScenes val · 17 classes · C+L · Train mask No

| Configuration | Backbone | Image H×W | mIoU | RayIoU | FPS | Hardware | Source |
|---|---|---|---|---|---|---|---|
| DAOcc · no mask | ResNet-50 | 256×704 | 48.3 | 48.4 | 7.8 | RTX 4090 | [Table III](https://arxiv.org/html/2409.19972v4) |

## Occ3D-nuScenes val · 17 classes · C+L · Train mask Yes

| Configuration | Backbone | Image H×W | mIoU | RayIoU | FPS | Hardware | Source |
|---|---|---|---|---|---|---|---|
| DAOcc · visible mask | ResNet-50 | 256×704 | 54.33 | — | 7.8 | RTX 4090 | [Table I](https://arxiv.org/abs/2409.19972) |
| RIOcc | ResNet-50 | 256×704 | 54.21 | — | — | — | [Table 1](https://openaccess.thecvf.com/content/ICCV2025/papers/Fan_RIOcc_Efficient_Cross-Modal_Fusion_Transformer_with_Collaborative_Feature_Refinement_for_ICCV_2025_paper.pdf) |

## Occ3D-nuScenes val · 17 classes · C+L · Train mask ?

| Configuration | Backbone | Image H×W | mIoU | RayIoU | FPS | Hardware | Source |
|---|---|---|---|---|---|---|---|
| DrivePI · single task | — | — | — | 46 | — | — | [Supp. Table 4](https://openaccess.thecvf.com/content/CVPR2026/supplemental/Liu_DrivePI_Spatial-aware_4D_CVPR_2026_supplemental.pdf) |
| MAAFOcc-BSA | ResNet-50 | 256×704 | 55.31 | — | — | — | [Results](https://github.com/iRobotVision/MAAFOcc#experimental-results) |
| Gau-Occ | ResNet-50 | — | 55.1 | — | — | — | [Table 2](https://arxiv.org/abs/2603.22852) |
| MAAFOcc | ResNet-50 | 256×704 | 54.69 | — | — | — | [Results](https://github.com/iRobotVision/MAAFOcc#experimental-results) |

## Occ3D-nuScenes val · 17 classes · C+R · Train mask Yes

| Configuration | Backbone | Image H×W | mIoU | RayIoU | FPS | Hardware | Source |
|---|---|---|---|---|---|---|---|
| RCGOcc · multi-frame | ResNet-50 | 256×704 | 47.0 | — | — | — | [Table 8](https://arxiv.org/html/2612.21626v1#Sx4.T8) |

## Occ3D-nuScenes val · 15 classes · C · Train mask No GT

| Configuration | Backbone | Image H×W | mIoU | RayIoU | FPS | Hardware | Source |
|---|---|---|---|---|---|---|---|
| QueryOcc+ · LiDAR supervision | ConvNeXt-Base | 900×1600 | 23.5 | 25.8 | — | — | [Tables 1, 3](https://openaccess.thecvf.com/content/CVPR2026/papers/Lilja_QueryOcc_Query-based_Self-Supervision_for_3D_Semantic_Occupancy_CVPR_2026_paper.pdf) |
| QueryOcc | ConvNeXt-Base | 256×704 | 21.3 | 23.6 | — | — | [Tables 1, 3](https://openaccess.thecvf.com/content/CVPR2026/papers/Lilja_QueryOcc_Query-based_Self-Supervision_for_3D_Semantic_Occupancy_CVPR_2026_paper.pdf) |
| PG-Occ | ResNet-50 | 256×704 | 15.15 | 13.92 | — | — | [Tables 1, 3](https://arxiv.org/pdf/2510.04759) |

## Occ3D-nuScenes val · 15 classes · C · Train mask Pseudo

| Configuration | Backbone | Image H×W | mIoU | RayIoU | FPS | Hardware | Source |
|---|---|---|---|---|---|---|---|
| ShelfOcc + STCOcc | ResNet-50 | 256×704 | 22.87 | 19.97 | — | — | [Tables 1, 2](https://openaccess.thecvf.com/content/CVPR2026/papers/Boeder_ShelfOcc_Native_3D_Supervision_beyond_LiDAR_for_Vision-Based_Occupancy_Estimation_CVPR_2026_paper.pdf) |
| ShelfOcc + CVT-Occ | ResNet-50 | 256×704 | 19.21 | 18.28 | — | — | [Tables 1, 2](https://openaccess.thecvf.com/content/CVPR2026/papers/Boeder_ShelfOcc_Native_3D_Supervision_beyond_LiDAR_for_Vision-Based_Occupancy_Estimation_CVPR_2026_paper.pdf) |
| ShelfOcc + COTR | ResNet-50 | 256×704 | 18.65 | 17.24 | — | — | [Tables 1, 2](https://openaccess.thecvf.com/content/CVPR2026/papers/Boeder_ShelfOcc_Native_3D_Supervision_beyond_LiDAR_for_Vision-Based_Occupancy_Estimation_CVPR_2026_paper.pdf) |

## Occ3D-nuScenes val · 15 classes · C · Train mask ?

| Configuration | Backbone | Image H×W | mIoU | RayIoU | FPS | Hardware | Source |
|---|---|---|---|---|---|---|---|
| FMC + HRW · TPVFormer | ResNet-50 | 256×704 | 19.1 | — | 7.15 | RTX 4090 | [Table 1](https://arxiv.org/html/2612.30791v1#S3.T1) |

## Occ3D-nuScenes val · 15 classes · C+L · Train mask ?

| Configuration | Backbone | Image H×W | mIoU | RayIoU | FPS | Hardware | Source |
|---|---|---|---|---|---|---|---|
| FMC + HRW · DAOcc | ResNet-50 | 256×704 | 28.78 | — | 11.24 | RTX 4090 | [Table 1](https://arxiv.org/html/2612.30791v1#S3.T1) |
| FMC + HRW · ALOcc-3D | ResNet-50 | 256×704 | 24.93 | — | 4.16 | RTX 4090 | [Table 1](https://arxiv.org/html/2612.30791v1#S3.T1) |

## Reading the results

- DAOcc uses separate runs for its visible-mask mIoU and its no-mask RayIoU. The FPS here uses the PyTorch configuration.
- StreamOcc (Moon) reports a no-mask RayIoU table. Its training mask for that row is unclear.
- RayLift reports its masked mIoU in Table 7. Its no-mask RayIoU and mIoU come from Table 1.
- FMC + HRW scores are zero-shot, class-agnostic supervision results. The visibility mask for training is unconfirmed.
- QueryOcc uses the input resolution from the supplement and model configuration. QueryOcc+ adds LiDAR supervision and feature distillation during training.
- The PreWorld scores measure current occupancy. Future forecasting needs a separate evaluation horizon.
- COTR retraining and BEVFormer and RenderOcc re-evaluations link to the papers that reported those specific numbers.
