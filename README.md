# Awesome 3D Occupancy Prediction

A problem-oriented reading list for autonomous driving. Each method links to the paper. The problem column condenses its abstract, and the next column explains the proposed solution.

**42 papers** · **30 entries with code** · **40 benchmark configurations**

[By research problem](Research_Problems.md) · [Leaderboard](Leaderboard.md) · [Surveys](#surveys) · [Datasets](#benchmarks-and-datasets) · [Contributing](CONTRIBUTING.md)

[3D occupancy prediction](#3d-occupancy-prediction) · [Semantic scene completion](#semantic-scene-completion) · [4D perception and occupancy flow](#4d-perception-and-occupancy-flow) · [Occupancy forecasting and world models](#occupancy-forecasting-and-world-models) · [Related baselines](#related-baselines) · [Preprints and technical reports](#preprints-and-technical-reports)

## Latest updates

**2026-12-28** · 42 entries added or revised, including [Dr.Occ](https://arxiv.org/abs/2603.01007), [DrivePI](https://arxiv.org/abs/2512.12799), [Gau-Occ](https://arxiv.org/abs/2603.22852), [OccAny](https://arxiv.org/abs/2603.23502).

**Inputs** · C = camera, L = LiDAR, R = radar, Occ = occupancy history. Inputs refer to inference. LiDAR supervision alone does not imply fusion at inference.

**Links** · Code = public implementation, Project = project page only, Related = related code or baseline, — = no verified public repository. Stars update via Shields.io.

## 3D occupancy prediction

[2026](#2026) · [2025](#2025) · [2024](#2024) · [2023](#2023)

### 2026

| Method | Publication | Input | Problem | Key idea | Representation | Code |
|---|---|---|---|---|---|---|
| [Dr.Occ](https://arxiv.org/abs/2603.01007) | CVPR 2026 | C | Geometric misalignment and spatial class imbalance | Use dense depth to align voxels and route regions to specialized experts. | Voxels | — |
| [Gau-Occ](https://arxiv.org/abs/2603.22852) | CVPR 2026 | C+L | Cost of dense voxel or BEV tensors | Complete LiDAR geometry, seed Gaussians and sample image features at their anchors. | Gaussians | — |
| [OccAny](https://arxiv.org/abs/2603.23502) | CVPR 2026 | C | Uncalibrated scenes outside the training domain | Combine segmentation cues with geometry rendered from novel views. | Metric occupancy | [Code](https://github.com/valeoai/OccAny) [![Stars](https://img.shields.io/github/stars/valeoai/OccAny?style=flat&label=%E2%98%85)](https://github.com/valeoai/OccAny/stargazers) |
| [QueryOcc](https://arxiv.org/abs/2511.17221) | CVPR 2026 | C | Spatial precision and scalability of 3D supervision | Sample independent space-time queries to learn continuous occupancy from sensor data. | 4D queries | [Code](https://github.com/zenseact/queryocc) [![Stars](https://img.shields.io/github/stars/zenseact/queryocc?style=flat&label=%E2%98%85)](https://github.com/zenseact/queryocc/stargazers) |
| [ShelfOcc](https://arxiv.org/abs/2511.15396) | CVPR 2026 | C | Geometric inconsistencies and depth bleeding | Fuse image-derived geometry and semantics into 3D pseudo-labels for occupancy training. | Voxel labels | — |
| [FDR-Occ](https://arxiv.org/abs/2607.03822) | ECCV 2026 | C | Locality bottleneck in camera-ray projection | Combine global factorized routing with local projections that preserve surface detail. | Global grid + planes | — |
| [StreamOcc](https://arxiv.org/abs/2503.22087) | ECCV 2026 | C | Warping distortions and motion misalignment | Correct warped voxel features and inject instance features into moving regions. | Voxels + queries | [Code](https://github.com/moonseokha/StreamOcc) [![Stars](https://img.shields.io/github/stars/moonseokha/StreamOcc?style=flat&label=%E2%98%85)](https://github.com/moonseokha/StreamOcc/stargazers) |
| [PG-Occ](https://arxiv.org/abs/2510.04759) | ICLR 2026 | C | Small objects in sparse open-vocabulary scenes | Densify Gaussians progressively and sample features according to their shape. | Gaussians | [Code](https://github.com/yanchi-3dv/PG-Occ) [![Stars](https://img.shields.io/github/stars/yanchi-3dv/PG-Occ?style=flat&label=%E2%98%85)](https://github.com/yanchi-3dv/PG-Occ/stargazers) |
| [DAOcc](https://arxiv.org/abs/2409.19972) | IEEE TCSVT 2026 | C+L | Limited supervision for fused features | Train with an auxiliary 3D detector and extend the BEV view range. | BEV | [Code](https://github.com/ZYang2077/DAOcc) [![Stars](https://img.shields.io/github/stars/ZYang2077/DAOcc?style=flat&label=%E2%98%85)](https://github.com/ZYang2077/DAOcc/stargazers) |
| [MAAFOcc](https://doi.org/10.1016/j.knosys.2026.116032) | KBS 2026 | C+L | Symmetric fusion and weak feature alignment | Align channels across sensors and adapt the weight of each stream to the task. | BEV | [Project](https://github.com/iRobotVision/MAAFOcc) [![Stars](https://img.shields.io/github/stars/iRobotVision/MAAFOcc?style=flat&label=%E2%98%85)](https://github.com/iRobotVision/MAAFOcc/stargazers) |

### 2025

| Method | Publication | Input | Problem | Key idea | Representation | Code |
|---|---|---|---|---|---|---|
| [GaussianFormer-2](https://arxiv.org/abs/2412.04384) | CVPR 2025 | C | Gaussians spent on empty regions | Combine local occupancy probabilities and model semantics separately. | Gaussians | [Code](https://github.com/huang-yh/GaussianFormer) [![Stars](https://img.shields.io/github/stars/huang-yh/GaussianFormer?style=flat&label=%E2%98%85)](https://github.com/huang-yh/GaussianFormer/stargazers) |
| [SDG-OCC](https://openaccess.thecvf.com/content/CVPR2025/papers/Duan_SDGOCC_Semantic_and_Depth-Guided_Birds-Eye_View_Transformation_for_3D_Multimodal_CVPR_2025_paper.pdf) | CVPR 2025 | C+L | Inaccurate depth estimation in image lifting | Guide the view transform with LiDAR depth and semantics, then distill fused features. | BEV | [Code](https://github.com/DzpLab/SDGOCC) [![Stars](https://img.shields.io/github/stars/DzpLab/SDGOCC?style=flat&label=%E2%98%85)](https://github.com/DzpLab/SDGOCC/stargazers) |
| [STCOcc](https://openaccess.thecvf.com/content/CVPR2025/papers/Liao_STCOcc_Sparse_Spatial-Temporal_Cascade_Renovation_for_3D_Occupancy_and_Scene_CVPR_2025_paper.pdf) | CVPR 2025 | C | Loss of local detail in implicit spatial and temporal modeling | Refine occupied regions in stages with sparse occlusion-aware attention. | Voxels | [Code](https://github.com/lzzzzzm/STCOcc) [![Stars](https://img.shields.io/github/stars/lzzzzzm/STCOcc?style=flat&label=%E2%98%85)](https://github.com/lzzzzzm/STCOcc/stargazers) |
| [ALOcc](https://arxiv.org/abs/2411.07725) | ICCV 2025 | C | Reliance on depth priors during lifting | Denoise depth during lifting and align 2D and 3D semantic prototypes. | BEV / voxels | [Code](https://github.com/cdb342/ALOcc) [![Stars](https://img.shields.io/github/stars/cdb342/ALOcc?style=flat&label=%E2%98%85)](https://github.com/cdb342/ALOcc/stargazers) |
| [CausalOcc](https://arxiv.org/abs/2509.08388) | ICCV 2025 | C | Cascading errors in modular pipelines | Use a causal loss to control how voxel gradients reach image features. | Lifted voxels | [Project](https://github.com/cdb342/CausalOcc) [![Stars](https://img.shields.io/github/stars/cdb342/CausalOcc?style=flat&label=%E2%98%85)](https://github.com/cdb342/CausalOcc/stargazers) |
| [RIOcc](https://openaccess.thecvf.com/content/ICCV2025/papers/Fan_RIOcc_Efficient_Cross-Modal_Fusion_Transformer_with_Collaborative_Feature_Refinement_for_ICCV_2025_paper.pdf) | ICCV 2025 | C+L | Occluded targets and distant information | Refine each sensor stream and fuse multiscale BEV features with attention. | BEV | — |
| [QuadricFormer](https://arxiv.org/abs/2506.10977) | NeurIPS 2025 | C | Ellipsoidal shape prior limits object geometry | Learn superquadric shapes to represent objects with fewer primitives. | Superquadrics | [Code](https://github.com/zuosc19/QuadricFormer) [![Stars](https://img.shields.io/github/stars/zuosc19/QuadricFormer?style=flat&label=%E2%98%85)](https://github.com/zuosc19/QuadricFormer/stargazers) |
| [VoxDet](https://arxiv.org/abs/2506.04623) | NeurIPS 2025 | C | Incomplete instances and ambiguous boundaries | Derive instance offsets from voxel labels and predict them alongside semantics. | Voxel offsets | [Code](https://github.com/vita-epfl/VoxDet) [![Stars](https://img.shields.io/github/stars/vita-epfl/VoxDet?style=flat&label=%E2%98%85)](https://github.com/vita-epfl/VoxDet/stargazers) |
| [SfmOcc](https://ieeexplore.ieee.org/document/10947319/) | IEEE RA-L 2025 | C | Dependence on manual or LiDAR labels | Build pseudo-labels from multi-view geometry and open-vocabulary semantic maps. | Voxels | [Code](https://github.com/PRBonn/SfmOcc) [![Stars](https://img.shields.io/github/stars/PRBonn/SfmOcc?style=flat&label=%E2%98%85)](https://github.com/PRBonn/SfmOcc/stargazers) |
| [OccFusion (Ming)](https://arxiv.org/abs/2403.01644) | IEEE T-IV 2025 | C+L+R | Sensitivity to lighting and weather | Fuse camera features with LiDAR and surround radar for robust perception. | BEV + voxels | [Code](https://github.com/DanielMing123/OCCFusion) [![Stars](https://img.shields.io/github/stars/DanielMing123/OCCFusion?style=flat&label=%E2%98%85)](https://github.com/DanielMing123/OCCFusion/stargazers) |

### 2024

| Method | Publication | Input | Problem | Key idea | Representation | Code |
|---|---|---|---|---|---|---|
| [COTR](https://arxiv.org/abs/2312.01919) | CVPR 2024 | C | Geometry lost in compressed views | Encode a compact 3D volume and decode grouped semantic masks. | Compact voxels | [Code](https://github.com/NotACracker/COTR) [![Stars](https://img.shields.io/github/stars/NotACracker/COTR?style=flat&label=%E2%98%85)](https://github.com/NotACracker/COTR/stargazers) |
| [PanoOcc](https://arxiv.org/abs/2306.10013) | CVPR 2024 | C | Fragmented perception of objects and background | Unify semantic and instance prediction with coarse-to-fine voxel queries. | Voxels | [Code](https://github.com/Robertwyq/PanoOcc) [![Stars](https://img.shields.io/github/stars/Robertwyq/PanoOcc?style=flat&label=%E2%98%85)](https://github.com/Robertwyq/PanoOcc/stargazers) |
| [GaussianFormer](https://arxiv.org/abs/2405.17429) | ECCV 2024 | C | Dense grids ignore sparsity and object scale | Refine semantic Gaussians from images and splat them into occupancy grids. | Gaussians | [Code](https://github.com/huang-yh/GaussianFormer) [![Stars](https://img.shields.io/github/stars/huang-yh/GaussianFormer?style=flat&label=%E2%98%85)](https://github.com/huang-yh/GaussianFormer/stargazers) |
| [SparseOcc (Liu)](https://arxiv.org/abs/2312.17118) | ECCV 2024 | C | Cost of dense volumes and depth-axis penalties | Decode sparse voxels with mask-guided sampling and evaluate surfaces with RayIoU. | Sparse voxels | [Code](https://github.com/MCG-NJU/SparseOcc) [![Stars](https://img.shields.io/github/stars/MCG-NJU/SparseOcc?style=flat&label=%E2%98%85)](https://github.com/MCG-NJU/SparseOcc/stargazers) |
| [OPUS](https://proceedings.neurips.cc/paper_files/paper/2024/file/d8ca28a32c05cd3b9b0940e43720f31b-Paper-Conference.pdf) | NeurIPS 2024 | C | Computation spent on empty voxels | Predict sets of occupied points directly with transformer queries. | Point sets | [Code](https://github.com/jbwang1997/OPUS) [![Stars](https://img.shields.io/github/stars/jbwang1997/OPUS?style=flat&label=%E2%98%85)](https://github.com/jbwang1997/OPUS/stargazers) |
| [RadOcc](https://arxiv.org/abs/2312.11829) | AAAI 2024 | C | Absence of geometric priors in images | Distill rendered depth and semantics from a multimodal teacher into a camera model. | Rendered voxels | — |
| [OccFusion (Zhang)](https://arxiv.org/abs/2403.05329) | ACCV 2024 | C+L | Ill-posed depth estimation in sensor fusion | Match images to LiDAR points directly and refine selected voxels with an active decoder. | Points + voxels | — |
| [RenderOcc](https://arxiv.org/abs/2309.09502) | ICRA 2024 | C | Sparse viewpoints for 2D rendering supervision | Sample auxiliary rays from adjacent frames to supervise volume rendering. | Density + semantics | [Code](https://github.com/pmj110119/RenderOcc) [![Stars](https://img.shields.io/github/stars/pmj110119/RenderOcc?style=flat&label=%E2%98%85)](https://github.com/pmj110119/RenderOcc/stargazers) |

### 2023

| Method | Publication | Input | Problem | Key idea | Representation | Code |
|---|---|---|---|---|---|---|
| [TPVFormer](https://arxiv.org/abs/2302.07817) | CVPR 2023 | C | Fine 3D structure lost in a single plane | Project points onto three perpendicular planes and sum their sampled features. | TPV | [Code](https://github.com/wzzheng/TPVFormer) [![Stars](https://img.shields.io/github/stars/wzzheng/TPVFormer?style=flat&label=%E2%98%85)](https://github.com/wzzheng/TPVFormer/stargazers) |
| [OccFormer](https://arxiv.org/abs/2304.05316) | ICCV 2023 | C | Efficient long-range encoding of 3D volumes | Process local horizontal slices and global scene context in two paths. | Voxels | [Code](https://github.com/zhangyp15/OccFormer) [![Stars](https://img.shields.io/github/stars/zhangyp15/OccFormer?style=flat&label=%E2%98%85)](https://github.com/zhangyp15/OccFormer/stargazers) |
| [SurroundOcc](https://arxiv.org/abs/2303.09551) | ICCV 2023 | C | Objects with arbitrary shapes and classes | Lift multiscale image features into 3D and fuse multiple sweeps for dense labels. | Voxels | [Code](https://github.com/weiyithu/SurroundOcc) [![Stars](https://img.shields.io/github/stars/weiyithu/SurroundOcc?style=flat&label=%E2%98%85)](https://github.com/weiyithu/SurroundOcc/stargazers) |

## Semantic scene completion

| Method | Publication | Input | Problem | Key idea | Representation | Code |
|---|---|---|---|---|---|---|
| [VoxFormer](https://arxiv.org/abs/2302.12251) | CVPR 2023 | C | Completing hidden geometry from visible surfaces | Start with visible occupied queries and propagate their features to masked voxels. | Sparse queries | [Code](https://github.com/NVlabs/VoxFormer) [![Stars](https://img.shields.io/github/stars/NVlabs/VoxFormer?style=flat&label=%E2%98%85)](https://github.com/NVlabs/VoxFormer/stargazers) |
| [MonoScene](https://arxiv.org/abs/2112.00726) | CVPR 2022 | C | 3D reconstruction from one RGB image | Project image features along viewing rays and learn 3D context for completion. | Voxels | [Code](https://github.com/astra-vision/MonoScene) [![Stars](https://img.shields.io/github/stars/astra-vision/MonoScene?style=flat&label=%E2%98%85)](https://github.com/astra-vision/MonoScene/stargazers) |
| [LMSCNet](https://arxiv.org/abs/2008.10559) | 3DV 2020 | L | Multiscale completion from sparse LiDAR scans | Use a 2D backbone and lightweight 3D heads at several resolutions. | Voxel grids | [Code](https://github.com/astra-vision/LMSCNet) [![Stars](https://img.shields.io/github/stars/astra-vision/LMSCNet?style=flat&label=%E2%98%85)](https://github.com/astra-vision/LMSCNet/stargazers) |

## 4D perception and occupancy flow

| Method | Publication | Input | Problem | Key idea | Representation | Code |
|---|---|---|---|---|---|---|
| [DrivePI](https://arxiv.org/abs/2512.12799) | CVPR 2026 | C+L | Fine-grained 3D outputs from multimodal language models | Decode occupancy, flow and driving actions in parallel from spatial features. | BEV tokens | [Code](https://github.com/happinesslz/DrivePI) [![Stars](https://img.shields.io/github/stars/happinesslz/DrivePI?style=flat&label=%E2%98%85)](https://github.com/happinesslz/DrivePI/stargazers) |
| [FlowAD](https://arxiv.org/abs/2603.13399) | ICLR 2026 | C | Missing ego-motion feedback in scene models | Use scene flow relative to the ego vehicle to model how motion changes observations. | Relative flow | [Related](https://github.com/AutoLab-SAI-SJTU/FlowAD) [![Stars](https://img.shields.io/github/stars/AutoLab-SAI-SJTU/FlowAD?style=flat&label=%E2%98%85)](https://github.com/AutoLab-SAI-SJTU/FlowAD/stargazers) |

## Occupancy forecasting and world models

| Method | Publication | Input | Problem | Key idea | Representation | Code |
|---|---|---|---|---|---|---|
| [PreWorld](https://proceedings.iclr.cc/paper_files/paper/2025/file/9c979c7a7bcc6a791c3b492697f97e1e-Paper-Conference.pdf) | ICLR 2025 | C | High annotation cost for outdoor 3D scenes | Pretrain a world model with rendered 2D signals before supervised 3D fine-tuning. | Voxel fields | [Code](https://github.com/getterupper/PreWorld) [![Stars](https://img.shields.io/github/stars/getterupper/PreWorld?style=flat&label=%E2%98%85)](https://github.com/getterupper/PreWorld/stargazers) |
| [OccWorld](https://arxiv.org/abs/2311.16038) | ECCV 2024 | Occ | Object boxes miss fine-grained scene evolution | Forecast occupancy tokens and ego motion with a temporal transformer. | Discrete tokens | [Code](https://github.com/wzzheng/OccWorld) [![Stars](https://img.shields.io/github/stars/wzzheng/OccWorld?style=flat&label=%E2%98%85)](https://github.com/wzzheng/OccWorld/stargazers) |

## Related baselines

Included for later occupancy evaluations. See the leaderboard for the evaluating paper.

| Method | Publication | Input | Problem | Key idea | Representation | Code |
|---|---|---|---|---|---|---|
| [BEVFormer](https://arxiv.org/abs/2203.17270) | ECCV 2022 | C | Fusion of spatial and temporal camera information | Use spatial cross-attention and temporal self-attention on BEV queries. | BEV | [Related](https://github.com/fundamentalvision/BEVFormer) [![Stars](https://img.shields.io/github/stars/fundamentalvision/BEVFormer?style=flat&label=%E2%98%85)](https://github.com/fundamentalvision/BEVFormer/stargazers) |

## Preprints and technical reports

Entries move to the published sections once a venue is confirmed. EvoGauss (Occupancy forecasting and world models)

| Method | Publication | Input | Problem | Key idea | Representation | Code |
|---|---|---|---|---|---|---|
| [EvoGauss](https://arxiv.org/abs/2612.00716) | arXiv 2026 | C+L | Structural drift in future scenes | Evolve semantic Gaussians with local rigidity constraints while predicting ego motion. | Gaussians | — |
| [FB-OCC](https://arxiv.org/abs/2307.01492) | Report 2023 | C | Adapting BEV perception to 3D occupancy prediction | Combine both projections with joint depth and semantic pretraining. | BEV + voxels | [Code](https://github.com/NVlabs/FB-BEV) [![Stars](https://img.shields.io/github/stars/NVlabs/FB-BEV?style=flat&label=%E2%98%85)](https://github.com/NVlabs/FB-BEV/stargazers) |
| [FlashOcc](https://arxiv.org/abs/2311.12058) | arXiv 2023 | C | Memory and computation overhead of 3D voxels | Perform convolutions in BEV and reshape channels into height bins. | BEV | [Code](https://github.com/Yzichen/FlashOCC) [![Stars](https://img.shields.io/github/stars/Yzichen/FlashOCC?style=flat&label=%E2%98%85)](https://github.com/Yzichen/FlashOCC/stargazers) |

## Surveys

- [A Survey on Occupancy Perception for Autonomous Driving](https://arxiv.org/abs/2405.05173) — sensor fusion and scene representations.
- [Vision-based 3D Occupancy Prediction in Autonomous Driving](https://arxiv.org/abs/2405.02595) — feature extraction, deployment and label efficiency.

## Benchmarks and datasets

| Benchmark | Focus | Resources |
|---|---|---|
| [Occ3D](https://arxiv.org/abs/2304.14365) | Visibility-aware occupancy on nuScenes and Waymo | [Data and tools](https://github.com/Tsinghua-MARS-Lab/Occ3D) |
| [OpenOccupancy](https://arxiv.org/abs/2303.03991) | Dense surrounding semantic occupancy on nuScenes | [Data and tools](https://github.com/JeffWang987/OpenOccupancy) |
| [Cam4DOcc](https://arxiv.org/abs/2311.17663) | Camera-only forecasting of future occupancy | [Data and tools](https://github.com/haomo-ai/Cam4DOcc) |

[Compare reported configurations](Leaderboard.md) · [Paper metadata](data/papers.json) · [Benchmark data](data/benchmarks.json)
