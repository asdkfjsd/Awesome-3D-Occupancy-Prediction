# Awesome 3D Occupancy Prediction

A problem-oriented reading list for autonomous driving. Method names link to papers or author records. The problem column condenses each abstract. Title-only records are marked explicitly.

**79 papers** · **39 entries with code** · **49 benchmark configurations**

[Conference tracker](Conferences.md) · [Candidates](Candidates.md) · [By research problem](Research_Problems.md) · [Leaderboard](Leaderboard.md) · [Surveys](#surveys) · [Datasets](#benchmarks-and-datasets) · [Contributing](CONTRIBUTING.md)

[3D occupancy prediction](#3d-occupancy-prediction) · [Semantic scene completion](#semantic-scene-completion) · [4D perception and occupancy flow](#4d-perception-and-occupancy-flow) · [Occupancy forecasting and world models](#occupancy-forecasting-and-world-models) · [Occupancy generation and simulation](#occupancy-generation-and-simulation) · [Indoor and embodied occupancy](#indoor-and-embodied-occupancy) · [Geometric LiDAR completion](#geometric-lidar-completion) · [Occupancy compression and downstream uses](#occupancy-compression-and-downstream-uses) · [Related baselines](#related-baselines) · [Preprints and technical reports](#preprints-and-technical-reports)

## Latest updates

[AAAI 2027 · 6 papers](Conferences.md#aaai-2027) · [ICLR 2027 · 13 papers](Conferences.md#iclr-2027)

**2026-12-30** · 18 entries added or revised. New arXiv listings this round include [OmniNWM-fast](https://arxiv.org/abs/2612.46525) (2026-12-30), [NS-Occ](https://arxiv.org/abs/2612.44764) (2026-12-29).

**Inputs** · C = camera, L = LiDAR, R = radar, Occ = occupancy history. Inputs refer to inference. LiDAR supervision alone does not imply fusion at inference.

**Links** · Code = public implementation, Project = project page only, Partial = some model components available, Demo = replay or visualization only, Related = related code or baseline, — = no verified public repository. Stars update via Shields.io.

## 3D occupancy prediction

[2027](#2027) · [2026](#2026) · [2025](#2025) · [2024](#2024) · [2023](#2023)

### 2027

| Method | Publication | Input | Problem | Key idea | Representation | Code |
|---|---|---|---|---|---|---|
| [Bridge Transformer](https://openreview.net/forum?id=EVGDt0sfcF) | [ICLR 2027](https://openreview.net/forum?id=EVGDt0sfcF&noteId=KMFqPcZYqt) | Multi-agent | Single-view errors propagated by ego-centered fusion | Refine every agent with inter-agent and local attention before decoding the ego grid. | Semantic Gaussians | — |
| [GaussianCollab](https://openreview.net/forum?id=XGEB8y8XOp) | [ICLR 2027](https://openreview.net/forum?id=XGEB8y8XOp&noteId=b3L27STGBj) | Multi-agent C | Communication cost of dense features across agents | Match Gaussian anchors and transmit selected compressed semantic queries. | Gaussian tokens | — |
| [VGGT-Occ](https://openreview.net/forum?id=hVrDl0zGtP) | [ICLR 2027](https://openreview.net/forum?id=hVrDl0zGtP&noteId=IzDTtLfeWP) | C | Projection geometry lost during cross-camera aggregation | Guide deformable attention with camera geometry and refine coarse features through gated fusion. | Multiscale voxels | — |
| [CoGS](https://liaex.github.io/publications/) | [AAAI 2027](https://github.com/kkkevin253/CoGS) | Multi-agent | Communication cost and limited supervision | Share 3D Gaussians for weakly supervised collaborative prediction (title only). | 3D Gaussians | [Project](https://github.com/kkkevin253/CoGS) [![Stars](https://img.shields.io/github/stars/kkkevin253/CoGS?style=flat&label=%E2%98%85)](https://github.com/kkkevin253/CoGS/stargazers) |
| [PaDO](https://arxiv.org/abs/2612.16394) | [AAAI 2027](https://arxiv.org/abs/2612.16394) | C | Mismatch between object and voxel supervision | Update detection and occupancy queries together and feed their shared context back to images. | Object + voxel queries | [Code](https://github.com/cvlab-uos/PaDO) [![Stars](https://img.shields.io/github/stars/cvlab-uos/PaDO?style=flat&label=%E2%98%85)](https://github.com/cvlab-uos/PaDO/stargazers) |
| [RCGOcc](https://arxiv.org/abs/2612.21626) | [AAAI 2027](https://arxiv.org/abs/2612.21626) | C+R | Uneven geometric detail and temporal misalignment | Split Gaussians by scale, compensate for motion and merge within each scale group. | Gaussians | — |

### 2026

| Method | Publication | Input | Problem | Key idea | Representation | Code |
|---|---|---|---|---|---|---|
| [Dr.Occ](https://arxiv.org/abs/2603.01007) | CVPR 2026 | C | Geometric misalignment and spatial class imbalance | Use dense depth to align voxels and route regions to specialized experts. | Voxels | — |
| [Gau-Occ](https://arxiv.org/abs/2603.22852) | CVPR 2026 | C+L | Cost of dense voxel or BEV tensors | Complete LiDAR geometry, seed Gaussians and sample image features at their anchors. | Gaussians | — |
| [OccAny](https://arxiv.org/abs/2603.23502) | CVPR 2026 | C | Uncalibrated scenes outside the training domain | Combine segmentation cues with geometry rendered from novel views. | Metric occupancy | [Code](https://github.com/valeoai/OccAny) [![Stars](https://img.shields.io/github/stars/valeoai/OccAny?style=flat&label=%E2%98%85)](https://github.com/valeoai/OccAny/stargazers) |
| [QueryOcc](https://arxiv.org/abs/2511.17221) | CVPR 2026 | C | Spatial precision and scalability of 3D supervision | Sample independent space-time queries to learn continuous occupancy from sensor data. | 4D queries | [Code](https://github.com/zenseact/queryocc) [![Stars](https://img.shields.io/github/stars/zenseact/queryocc?style=flat&label=%E2%98%85)](https://github.com/zenseact/queryocc/stargazers) |
| [ShelfOcc](https://arxiv.org/abs/2511.15396) | CVPR 2026 | C | Geometric inconsistencies and depth bleeding | Fuse image-derived geometry and semantics into 3D pseudo-labels for occupancy training. | Voxel labels | — |
| [FDR-Occ](https://arxiv.org/abs/2607.03822) | ECCV 2026 | C | Locality bottleneck in camera-ray projection | Combine global factorized routing with local projections that preserve surface detail. | Global grid + planes | — |
| [StreamOcc (Moon)](https://arxiv.org/abs/2503.22087) | [ECCV 2026](https://github.com/moonseokha/StreamOcc) | C | Warping distortions and motion misalignment | Correct warped voxel features and inject instance features into moving regions. | Voxels + queries | [Code](https://github.com/moonseokha/StreamOcc) [![Stars](https://img.shields.io/github/stars/moonseokha/StreamOcc?style=flat&label=%E2%98%85)](https://github.com/moonseokha/StreamOcc/stargazers) |
| [EvoOcc](https://openreview.net/forum?id=0PrltFkr6P) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/156095) | Paired OCC outputs | Different latencies of fast and accurate predictors | Update ego and scene states separately as asynchronous occupancy predictions arrive. | Continuous dynamics | — |
| [PG-Occ](https://arxiv.org/abs/2510.04759) | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10007596) | C | Small objects in sparse open-vocabulary scenes | Densify Gaussians progressively and sample features according to their shape. | Gaussians | [Code](https://github.com/yanchi-3dv/PG-Occ) [![Stars](https://img.shields.io/github/stars/yanchi-3dv/PG-Occ?style=flat&label=%E2%98%85)](https://github.com/yanchi-3dv/PG-Occ/stargazers) |
| [S2GO](https://iclr.cc/virtual/2026/poster/10006487) | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10006487) | C | Dense representations slow temporal updates | Stream compact queries between frames and decode them into semantic Gaussians. | Sparse Gaussians | — |
| [DAOcc](https://arxiv.org/abs/2409.19972) | IEEE TCSVT 2026 | C+L | Limited supervision for fused features | Train with an auxiliary 3D detector and extend the BEV view range. | BEV | [Code](https://github.com/ZYang2077/DAOcc) [![Stars](https://img.shields.io/github/stars/ZYang2077/DAOcc?style=flat&label=%E2%98%85)](https://github.com/ZYang2077/DAOcc/stargazers) |
| [FMOcc](https://arxiv.org/abs/2507.02250) | [IEEE TCSVT 2026](https://doi.org/10.1109/TCSVT.2026.3767678) | C | Occluded and distant regions with few input frames | Recover missing features by flow matching and selectively filter triplane features to limit interference from empty space. | TPV | — |
| [STaR](https://arxiv.org/abs/2612.27906) | [ACRA 2026](https://arxiv.org/abs/2612.27906) | R or C+R | Incomplete surfaces in sparse radar observations | Align radar history to ego motion, update it with a learned gate and optionally incorporate camera semantics. | BEV | — |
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
| [FlowAD](https://arxiv.org/abs/2603.13399) | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10007617) | C | Missing ego-motion feedback in scene models | Use scene flow relative to the ego vehicle to model how motion changes observations. | Relative flow | [Related](https://github.com/AutoLab-SAI-SJTU/FlowAD) [![Stars](https://img.shields.io/github/stars/AutoLab-SAI-SJTU/FlowAD?style=flat&label=%E2%98%85)](https://github.com/AutoLab-SAI-SJTU/FlowAD/stargazers) |

## Occupancy forecasting and world models

| Method | Publication | Input | Problem | Key idea | Representation | Code |
|---|---|---|---|---|---|---|
| [EvoWorld](https://openreview.net/forum?id=4D9gkWAVWM) | [ICLR 2027](https://openreview.net/forum?id=4D9gkWAVWM&noteId=k3EtKWHe2s) | C | Fixed-step forecasts limit temporal flexibility | Predict Gaussian shape, velocity and temporal support once for parallel queries at arbitrary times. | 4D Gaussians | — |
| [InfraWorld](https://openreview.net/forum?id=cdEhL4sZlE) | [ICLR 2027](https://openreview.net/forum?id=cdEhL4sZlE&noteId=AqJ0fOd3rg) | Occ | Sparse local motion within a stable roadside scene | Track motion with persistent queries and update the global BEV state selectively. | BEV + motion queries | — |
| [KIO-World](https://openreview.net/forum?id=JLbPhgsExJ) | [ICLR 2027](https://openreview.net/forum?id=JLbPhgsExJ&noteId=sExuieuUn1) | C | Misaligned historical sampling across forecast horizons | Share a kinematic state across time and refine anchor pose separately from point geometry. | Sparse anchors | — |
| [CoWM-Forecast](https://arxiv.org/abs/2612.29959) | [AAAI 2027](https://arxiv.org/abs/2612.29959) | Multi-agent Occ | Occluded and out-of-range regions in ego-only forecasts | Transmit compact token indices and propagate pose-aligned evidence from neighboring vehicles. | BEV tokens | [Project](https://github.com/hejliang5/CoWM-Forecast) [![Stars](https://img.shields.io/github/stars/hejliang5/CoWM-Forecast?style=flat&label=%E2%98%85)](https://github.com/hejliang5/CoWM-Forecast/stargazers) |
| [StreamOcc (Wu)](https://arxiv.org/abs/2612.05243) | [AAAI 2027](https://arxiv.org/abs/2612.05243) | C + ego state | Accumulated errors and fixed output timestamps | Fit a continuous Gaussian field over the forecast interval and query it at arbitrary times. | 4D Gaussians | [Code](https://github.com/jupwalker/StreamOcc) [![Stars](https://img.shields.io/github/stars/jupwalker/StreamOcc?style=flat&label=%E2%98%85)](https://github.com/jupwalker/StreamOcc/stargazers) |
| [ADTT](https://openreview.net/forum?id=TVtLbFPjtb) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/152382) | Occ + ego trajectory | Redundant prediction of unchanged regions | Align triplanes with ego motion, predict residual changes and add them to the aligned prior. | Triplanes | [Partial](https://github.com/kyoran/ADTT) [![Stars](https://img.shields.io/github/stars/kyoran/ADTT?style=flat&label=%E2%98%85)](https://github.com/kyoran/ADTT/stargazers) |
| [FreeOcc (Zhang)](https://arxiv.org/abs/2611.08128) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/149840) | L + ego trajectory | Cost of separating ego motion from scene dynamics | Remove planned ego motion geometrically and solve residual flow only in uncertain regions. | 4D voxels | [Project](https://github.com/realkris10240/FreeOcc) [![Stars](https://img.shields.io/github/stars/realkris10240/FreeOcc?style=flat&label=%E2%98%85)](https://github.com/realkris10240/FreeOcc/stargazers) |
| [OccStress](https://openreview.net/forum?id=k1vpGWtKyd) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139118) | Sensors or Occ | Propagation of temporal errors through forecasting | Inject corruptions at controlled times and evaluate perception errors separately from forecasting sensitivity. | Corrupted sequences | [Code](https://github.com/InSAI-Lab/OccStress) [![Stars](https://img.shields.io/github/stars/InSAI-Lab/OccStress?style=flat&label=%E2%98%85)](https://github.com/InSAI-Lab/OccStress/stargazers) |
| [OccProphet](https://iclr.cc/virtual/2025/poster/27927) | [ICLR 2025](https://iclr.cc/virtual/2025/poster/27927) | C | Training and inference cost of occupancy forecasting | Aggregate historical features with an observer, predict future states and refine them. | 4D voxels | [Code](https://github.com/JLChen-C/OccProphet) [![Stars](https://img.shields.io/github/stars/JLChen-C/OccProphet?style=flat&label=%E2%98%85)](https://github.com/JLChen-C/OccProphet/stargazers) |
| [PreWorld](https://proceedings.iclr.cc/paper_files/paper/2025/file/9c979c7a7bcc6a791c3b492697f97e1e-Paper-Conference.pdf) | [ICLR 2025](https://iclr.cc/virtual/2025/poster/28213) | C | High annotation cost for outdoor 3D scenes | Pretrain a world model with rendered 2D signals before supervised 3D fine-tuning. | Voxel fields | [Code](https://github.com/getterupper/PreWorld) [![Stars](https://img.shields.io/github/stars/getterupper/PreWorld?style=flat&label=%E2%98%85)](https://github.com/getterupper/PreWorld/stargazers) |
| [OccWorld](https://arxiv.org/abs/2311.16038) | ECCV 2024 | Occ | Object boxes miss fine-grained scene evolution | Forecast occupancy tokens and ego motion with a temporal transformer. | Discrete tokens | [Code](https://github.com/wzzheng/OccWorld) [![Stars](https://img.shields.io/github/stars/wzzheng/OccWorld?style=flat&label=%E2%98%85)](https://github.com/wzzheng/OccWorld/stargazers) |

## Occupancy generation and simulation

| Method | Publication | Input | Problem | Key idea | Representation | Code |
|---|---|---|---|---|---|---|
| [OccSim](https://openreview.net/forum?id=3xacAhxAf0) | [ICLR 2027](https://openreview.net/forum?id=3xacAhxAf0&noteId=LPY3C4MHZI) | Initial frame + actions | Dependence on continuous driving logs and HD maps | Roll out static geometry with rigid transforms and populate it with reactive agents. | Occupancy grids | [Project](https://github.com/Orbis36/OccSim) [![Stars](https://img.shields.io/github/stars/Orbis36/OccSim?style=flat&label=%E2%98%85)](https://github.com/Orbis36/OccSim/stargazers) |
| [DynamicCity](https://iclr.cc/virtual/2025/poster/29953) | [ICLR 2025](https://iclr.cc/virtual/2025/poster/29953) | Scene conditions | Single-frame generation misses urban dynamics | Encode occupancy sequences into six planes and generate dynamic scenes with diffusion. | HexPlane | [Code](https://github.com/3DTopia/DynamicCity) [![Stars](https://img.shields.io/github/stars/3DTopia/DynamicCity?style=flat&label=%E2%98%85)](https://github.com/3DTopia/DynamicCity/stargazers) |

## Indoor and embodied occupancy

| Method | Publication | Input | Problem | Key idea | Representation | Code |
|---|---|---|---|---|---|---|
| [Sim2Occ](https://openreview.net/forum?id=a7NQGF5DNR) | [ICLR 2027](https://openreview.net/forum?id=a7NQGF5DNR&noteId=QRRVNSKPrY) | Rendered views | Limited scale of supervised indoor data | Align rendered views with synthetic occupancy labels for pretraining and transfer. | Synthetic voxels | — |
| [VEOcc++](https://openreview.net/forum?id=tHkXsjjuqN) | [ICLR 2027](https://openreview.net/forum?id=tHkXsjjuqN&noteId=z3CJsGaIeP) | Visual sequence | Online updates and offline refinement of the same map | Maintain reliable voxel features online and reuse cached observations for global refinement. | Sparse voxel map | — |
| [ObsOcc](https://arxiv.org/abs/2612.18211) | [AAAI 2027](https://arxiv.org/abs/2612.18211) | Visual observations | Ambiguity between empty and unknown space | Model interactions along each ray and accumulate evidence in a streaming voxel map. | Gaussians + voxels | [Code](https://github.com/lurrrt/ObsOcc) [![Stars](https://img.shields.io/github/stars/lurrrt/ObsOcc?style=flat&label=%E2%98%85)](https://github.com/lurrrt/ObsOcc/stargazers) |
| [AdaOcc](https://openreview.net/forum?id=QlTrxoZXUR) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/152734) | RGB + depth or LiDAR | Variable sensor setups and compute budgets | Adapt geometry encoding to available observations and vary query count and decoder depth. | Sparse points | [Code](https://github.com/wangjl-nb/AdaOcc) [![Stars](https://img.shields.io/github/stars/wangjl-nb/AdaOcc?style=flat&label=%E2%98%85)](https://github.com/wangjl-nb/AdaOcc/stargazers) |

## Geometric LiDAR completion

| Method | Publication | Input | Problem | Key idea | Representation | Code |
|---|---|---|---|---|---|---|
| [BeamScene](https://openreview.net/forum?id=hDLLRkfOGI) | [ICLR 2027](https://openreview.net/forum?id=hDLLRkfOGI&noteId=hW9umLUY0M) | L | Sparse returns and hand-set visibility rules | Use the physical beam footprint to place points and select feature scales in one pass. | Point clouds | — |
| [LiTE](https://openreview.net/forum?id=cJlLf6k9Vc) | [ICLR 2027](https://openreview.net/forum?id=cJlLf6k9Vc&noteId=RJGr0wTIh0) | L | Repeated backbone calls in diffusion completion | Simulate intermediate denoising states within one backbone pass. | Latent trajectories | [Code](https://github.com/Chandery/LiTE-LiDAR-Trajectory-Evolution) [![Stars](https://img.shields.io/github/stars/Chandery/LiTE-LiDAR-Trajectory-Evolution?style=flat&label=%E2%98%85)](https://github.com/Chandery/LiTE-LiDAR-Trajectory-Evolution/stargazers) |

## Occupancy compression and downstream uses

| Method | Publication | Input | Problem | Key idea | Representation | Code |
|---|---|---|---|---|---|---|
| [BiOcc](https://openreview.net/forum?id=cZLSlieb3M) | [ICLR 2027](https://openreview.net/forum?id=cZLSlieb3M&noteId=v2HYSj6cI8) | Occ | Bandwidth overhead of dense occupancy transmission | Use early semantic labels to code geometry and recovered geometry to code finer labels. | Geometry + labels | — |
| [PhysDrive](https://openreview.net/forum?id=ogCWEINKKm) | [ICLR 2027](https://openreview.net/forum?id=ogCWEINKKm&noteId=qAAR7Xkvv8) | Vision + language | Weak supervision of intermediate driving features | Supervise internal geometry and dynamics with current and future occupancy during training. | 4D supervision | — |
| [OccDriver](https://iclr.cc/virtual/2026/poster/10008686) | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10008686) | Scene + agent context | Behavioral uncertainty in trajectory planning | Predict occupancy flow for candidate trajectories and refine each plan using future interactions. | Occupancy flow | — |

## Related baselines

Included for later occupancy evaluations. See the leaderboard for the evaluating paper.

| Method | Publication | Input | Problem | Key idea | Representation | Code |
|---|---|---|---|---|---|---|
| [BEVFormer](https://arxiv.org/abs/2203.17270) | ECCV 2022 | C | Fusion of spatial and temporal camera information | Use spatial cross-attention and temporal self-attention on BEV queries. | BEV | [Related](https://github.com/fundamentalvision/BEVFormer) [![Stars](https://img.shields.io/github/stars/fundamentalvision/BEVFormer?style=flat&label=%E2%98%85)](https://github.com/fundamentalvision/BEVFormer/stargazers) |

## Preprints and technical reports

Entries move to the published sections once a venue is confirmed. EvoGauss (Occupancy forecasting and world models) · NS-Occ (Indoor and embodied occupancy) · OmniNWM-fast (Occupancy compression and downstream uses) · RRDrive (RiskOcc) (Occupancy compression and downstream uses)

| Method | Publication | Input | Problem | Key idea | Representation | Code |
|---|---|---|---|---|---|---|
| [EvoGauss](https://arxiv.org/abs/2612.00716) | arXiv 2026 | C+L | Structural drift in future scenes | Evolve semantic Gaussians with local rigidity constraints while predicting ego motion. | Gaussians | — |
| [FMC + HRW](https://arxiv.org/abs/2612.30791) | arXiv 2026 | C or C+L | Motion ghosting and rare feature imbalance | Compensate for motion between LiDAR sweeps and upweight rare features using hierarchical prototypes. | Voxel targets | — |
| [NS-Occ](https://arxiv.org/abs/2612.44764) | arXiv 2026 | RGB-D | Missing interiors and false occupancy in narrow gaps | Seed interior Gaussians along surface normals and require stronger geometric evidence for ambiguous voxels. | Gaussians | [Code](https://github.com/encounter7777/NS-Occ) [![Stars](https://img.shields.io/github/stars/encounter7777/NS-Occ?style=flat&label=%E2%98%85)](https://github.com/encounter7777/NS-Occ/stargazers) |
| [OmniNWM-fast](https://arxiv.org/abs/2612.46525) | arXiv 2026 | Front camera + ego trajectory | Scene evolution tied to a single viewpoint | Separate scene time from viewing pose and use aligned history to predict front-view occupancy and LiDAR returns. | 4D Gaussians | [Demo](https://github.com/Ma-Zhuang/OmniNWM/tree/fast) [![Stars](https://img.shields.io/github/stars/Ma-Zhuang/OmniNWM?style=flat&label=%E2%98%85)](https://github.com/Ma-Zhuang/OmniNWM/stargazers) |
| [RayLift](https://arxiv.org/abs/2612.26376) | arXiv 2026 | C | Rank-one lifting blurs class distinctions along a ray | Mix multiple feature heads at each depth using geometry-conditioned optimal transport before voxel aggregation. | Ray features + voxels | — |
| [RoadOcc](https://arxiv.org/abs/2609.27677) | arXiv 2026 | Roadside C | Motion-aligned history can lack matching semantics | Use same-class evidence to choose fixed history, motion-aligned history or fresh image features at each voxel. | Voxels | — |
| [RRDrive (RiskOcc)](https://arxiv.org/abs/2609.21486) | arXiv 2026 | C | Compact scene registers lose trajectory-selection cues | Encode risk as tokens for candidate generation and sample the risk map along each trajectory for ranking. | 2D risk map | — |
| [SPOT-Occ](https://arxiv.org/abs/2602.04240) | arXiv 2026 | C | Cost of dense attention over irregular sparse voxels | Select salient prototypes for each query and supervise their associations with masks during training. | Sparse voxels | — |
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
