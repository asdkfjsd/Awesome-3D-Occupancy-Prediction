# Conference tracker

[Catalogue](README.md) · [Unreviewed candidates](Candidates.md)

[AAAI 2027](#aaai-2027) · [ICLR 2027](#iclr-2027) · [ACRA 2026](#acra-2026) · [CVPR 2026](#cvpr-2026) · [ECCV 2026](#eccv-2026) · [ICLR 2026](#iclr-2026) · [NeurIPS 2026](#neurips-2026) · [CVPR 2025](#cvpr-2025) · [ICCV 2025](#iccv-2025) · [ICLR 2025](#iclr-2025) · [NeurIPS 2025](#neurips-2025) · [AAAI 2024](#aaai-2024) · [CVPR 2024](#cvpr-2024) · [ECCV 2024](#eccv-2024) · [NeurIPS 2024](#neurips-2024) · [CVPR 2023](#cvpr-2023) · [ICCV 2023](#iccv-2023) · [CVPR 2022](#cvpr-2022) · [ECCV 2022](#eccv-2022)

The tables cover all tasks in this catalogue. Click the venue to check its evidence. AAAI 2027 entries use author announcements or publication lists pending the full proceedings. ICLR 2027 links point to the decision notes. We matched forum and decision IDs from [the decision export](https://huggingface.co/datasets/ngocquanofficial/iclr2027-submissions) and [the accepted-paper index](https://github.com/23whguo/iclr-2027-accepted-papers). Both reflect OpenReview data. Conditional offers and unconfirmed submissions are excluded.

The daily scan uses public metadata from arXiv, Crossref and conference programs. Coverage depends on when each source publishes its records. Missing papers can be submitted through a pull request.

## AAAI 2027

| Method | Venue | Task | Problem | Key idea | Code |
|---|---|---|---|---|---|
| [CoGS](https://liaex.github.io/publications/) | [AAAI 2027](https://github.com/kkkevin253/CoGS) | 3D occupancy prediction | Communication cost and limited supervision | Share 3D Gaussians for weakly supervised collaborative prediction (title only). | [Project](https://github.com/kkkevin253/CoGS) [![Stars](https://img.shields.io/github/stars/kkkevin253/CoGS?style=flat&label=%E2%98%85)](https://github.com/kkkevin253/CoGS/stargazers) |
| [CoWM-Forecast](https://arxiv.org/abs/2612.29959) | [AAAI 2027](https://arxiv.org/abs/2612.29959) | Occupancy forecasting and world models | Occluded and out-of-range regions in ego-only forecasts | Transmit compact token indices and propagate pose-aligned evidence from neighboring vehicles. | [Project](https://github.com/hejliang5/CoWM-Forecast) [![Stars](https://img.shields.io/github/stars/hejliang5/CoWM-Forecast?style=flat&label=%E2%98%85)](https://github.com/hejliang5/CoWM-Forecast/stargazers) |
| [ObsOcc](https://arxiv.org/abs/2612.18211) | [AAAI 2027](https://arxiv.org/abs/2612.18211) | Indoor and embodied occupancy | Ambiguity between empty and unknown space | Model interactions along each ray and accumulate evidence in a streaming voxel map. | [Code](https://github.com/lurrrt/ObsOcc) [![Stars](https://img.shields.io/github/stars/lurrrt/ObsOcc?style=flat&label=%E2%98%85)](https://github.com/lurrrt/ObsOcc/stargazers) |
| [PaDO](https://arxiv.org/abs/2612.16394) | [AAAI 2027](https://arxiv.org/abs/2612.16394) | 3D occupancy prediction | Mismatch between object and voxel supervision | Update detection and occupancy queries together and feed their shared context back to images. | [Code](https://github.com/cvlab-uos/PaDO) [![Stars](https://img.shields.io/github/stars/cvlab-uos/PaDO?style=flat&label=%E2%98%85)](https://github.com/cvlab-uos/PaDO/stargazers) |
| [RCGOcc](https://arxiv.org/abs/2612.21626) | [AAAI 2027](https://arxiv.org/abs/2612.21626) | 3D occupancy prediction | Uneven geometric detail and temporal misalignment | Split Gaussians by scale, compensate for motion and merge within each scale group. | — |
| [StreamOcc (Wu)](https://arxiv.org/abs/2612.05243) | [AAAI 2027](https://arxiv.org/abs/2612.05243) | Occupancy forecasting and world models | Accumulated errors and fixed output timestamps | Fit a continuous Gaussian field over the forecast interval and query it at arbitrary times. | [Code](https://github.com/jupwalker/StreamOcc) [![Stars](https://img.shields.io/github/stars/jupwalker/StreamOcc?style=flat&label=%E2%98%85)](https://github.com/jupwalker/StreamOcc/stargazers) |

## ICLR 2027

| Method | Venue | Task | Problem | Key idea | Code |
|---|---|---|---|---|---|
| [BeamScene](https://openreview.net/forum?id=hDLLRkfOGI) | [ICLR 2027](https://openreview.net/forum?id=hDLLRkfOGI&noteId=hW9umLUY0M) | Geometric LiDAR completion | Sparse returns and hand-set visibility rules | Use the physical beam footprint to place points and select feature scales in one pass. | — |
| [BiOcc](https://openreview.net/forum?id=cZLSlieb3M) | [ICLR 2027](https://openreview.net/forum?id=cZLSlieb3M&noteId=v2HYSj6cI8) | Occupancy compression and downstream uses | Bandwidth overhead of dense occupancy transmission | Use early semantic labels to code geometry and recovered geometry to code finer labels. | — |
| [Bridge Transformer](https://openreview.net/forum?id=EVGDt0sfcF) | [ICLR 2027](https://openreview.net/forum?id=EVGDt0sfcF&noteId=KMFqPcZYqt) | 3D occupancy prediction | Single-view errors propagated by ego-centered fusion | Refine every agent with inter-agent and local attention before decoding the ego grid. | — |
| [EvoWorld](https://openreview.net/forum?id=4D9gkWAVWM) | [ICLR 2027](https://openreview.net/forum?id=4D9gkWAVWM&noteId=k3EtKWHe2s) | Occupancy forecasting and world models | Fixed-step forecasts limit temporal flexibility | Predict Gaussian shape, velocity and temporal support once for parallel queries at arbitrary times. | — |
| [GaussianCollab](https://openreview.net/forum?id=XGEB8y8XOp) | [ICLR 2027](https://openreview.net/forum?id=XGEB8y8XOp&noteId=b3L27STGBj) | 3D occupancy prediction | Communication cost of dense features across agents | Match Gaussian anchors and transmit selected compressed semantic queries. | — |
| [InfraWorld](https://openreview.net/forum?id=cdEhL4sZlE) | [ICLR 2027](https://openreview.net/forum?id=cdEhL4sZlE&noteId=AqJ0fOd3rg) | Occupancy forecasting and world models | Sparse local motion within a stable roadside scene | Track motion with persistent queries and update the global BEV state selectively. | — |
| [KIO-World](https://openreview.net/forum?id=JLbPhgsExJ) | [ICLR 2027](https://openreview.net/forum?id=JLbPhgsExJ&noteId=sExuieuUn1) | Occupancy forecasting and world models | Misaligned historical sampling across forecast horizons | Share a kinematic state across time and refine anchor pose separately from point geometry. | — |
| [LiTE](https://openreview.net/forum?id=cJlLf6k9Vc) | [ICLR 2027](https://openreview.net/forum?id=cJlLf6k9Vc&noteId=RJGr0wTIh0) | Geometric LiDAR completion | Repeated backbone calls in diffusion completion | Simulate intermediate denoising states within one backbone pass. | [Code](https://github.com/Chandery/LiTE-LiDAR-Trajectory-Evolution) [![Stars](https://img.shields.io/github/stars/Chandery/LiTE-LiDAR-Trajectory-Evolution?style=flat&label=%E2%98%85)](https://github.com/Chandery/LiTE-LiDAR-Trajectory-Evolution/stargazers) |
| [OccSim](https://openreview.net/forum?id=3xacAhxAf0) | [ICLR 2027](https://openreview.net/forum?id=3xacAhxAf0&noteId=LPY3C4MHZI) | Occupancy generation and simulation | Dependence on continuous driving logs and HD maps | Roll out static geometry with rigid transforms and populate it with reactive agents. | [Project](https://github.com/Orbis36/OccSim) [![Stars](https://img.shields.io/github/stars/Orbis36/OccSim?style=flat&label=%E2%98%85)](https://github.com/Orbis36/OccSim/stargazers) |
| [PhysDrive](https://openreview.net/forum?id=ogCWEINKKm) | [ICLR 2027](https://openreview.net/forum?id=ogCWEINKKm&noteId=qAAR7Xkvv8) | Occupancy compression and downstream uses | Weak supervision of intermediate driving features | Supervise internal geometry and dynamics with current and future occupancy during training. | — |
| [Sim2Occ](https://openreview.net/forum?id=a7NQGF5DNR) | [ICLR 2027](https://openreview.net/forum?id=a7NQGF5DNR&noteId=QRRVNSKPrY) | Indoor and embodied occupancy | Limited scale of supervised indoor data | Align rendered views with synthetic occupancy labels for pretraining and transfer. | — |
| [VEOcc++](https://openreview.net/forum?id=tHkXsjjuqN) | [ICLR 2027](https://openreview.net/forum?id=tHkXsjjuqN&noteId=z3CJsGaIeP) | Indoor and embodied occupancy | Online updates and offline refinement of the same map | Maintain reliable voxel features online and reuse cached observations for global refinement. | — |
| [VGGT-Occ](https://openreview.net/forum?id=hVrDl0zGtP) | [ICLR 2027](https://openreview.net/forum?id=hVrDl0zGtP&noteId=IzDTtLfeWP) | 3D occupancy prediction | Projection geometry lost during cross-camera aggregation | Guide deformable attention with camera geometry and refine coarse features through gated fusion. | — |

## ACRA 2026

| Method | Venue | Task | Problem | Key idea | Code |
|---|---|---|---|---|---|
| [STaR](https://arxiv.org/abs/2612.27906) | [ACRA 2026](https://arxiv.org/abs/2612.27906) | 3D occupancy prediction | Incomplete surfaces in sparse radar observations | Align radar history to ego motion, update it with a learned gate and optionally incorporate camera semantics. | — |

## CVPR 2026

| Method | Venue | Task | Problem | Key idea | Code |
|---|---|---|---|---|---|
| [Dr.Occ](https://arxiv.org/abs/2603.01007) | CVPR 2026 | 3D occupancy prediction | Geometric misalignment and spatial class imbalance | Use dense depth to align voxels and route regions to specialized experts. | — |
| [DrivePI](https://arxiv.org/abs/2512.12799) | CVPR 2026 | 4D perception and occupancy flow | Fine-grained 3D outputs from multimodal language models | Decode occupancy, flow and driving actions in parallel from spatial features. | [Code](https://github.com/happinesslz/DrivePI) [![Stars](https://img.shields.io/github/stars/happinesslz/DrivePI?style=flat&label=%E2%98%85)](https://github.com/happinesslz/DrivePI/stargazers) |
| [Gau-Occ](https://arxiv.org/abs/2603.22852) | CVPR 2026 | 3D occupancy prediction | Cost of dense voxel or BEV tensors | Complete LiDAR geometry, seed Gaussians and sample image features at their anchors. | — |
| [OccAny](https://arxiv.org/abs/2603.23502) | CVPR 2026 | 3D occupancy prediction | Uncalibrated scenes outside the training domain | Combine segmentation cues with geometry rendered from novel views. | [Code](https://github.com/valeoai/OccAny) [![Stars](https://img.shields.io/github/stars/valeoai/OccAny?style=flat&label=%E2%98%85)](https://github.com/valeoai/OccAny/stargazers) |
| [QueryOcc](https://arxiv.org/abs/2511.17221) | CVPR 2026 | 3D occupancy prediction | Spatial precision and scalability of 3D supervision | Sample independent space-time queries to learn continuous occupancy from sensor data. | [Code](https://github.com/zenseact/queryocc) [![Stars](https://img.shields.io/github/stars/zenseact/queryocc?style=flat&label=%E2%98%85)](https://github.com/zenseact/queryocc/stargazers) |
| [ShelfOcc](https://arxiv.org/abs/2511.15396) | CVPR 2026 | 3D occupancy prediction | Geometric inconsistencies and depth bleeding | Fuse image-derived geometry and semantics into 3D pseudo-labels for occupancy training. | — |

## ECCV 2026

| Method | Venue | Task | Problem | Key idea | Code |
|---|---|---|---|---|---|
| [FDR-Occ](https://arxiv.org/abs/2607.03822) | ECCV 2026 | 3D occupancy prediction | Locality bottleneck in camera-ray projection | Combine global factorized routing with local projections that preserve surface detail. | — |
| [StreamOcc (Moon)](https://arxiv.org/abs/2503.22087) | [ECCV 2026](https://github.com/moonseokha/StreamOcc) | 3D occupancy prediction | Warping distortions and motion misalignment | Correct warped voxel features and inject instance features into moving regions. | [Code](https://github.com/moonseokha/StreamOcc) [![Stars](https://img.shields.io/github/stars/moonseokha/StreamOcc?style=flat&label=%E2%98%85)](https://github.com/moonseokha/StreamOcc/stargazers) |

## ICLR 2026

| Method | Venue | Task | Problem | Key idea | Code |
|---|---|---|---|---|---|
| [FlowAD](https://arxiv.org/abs/2603.13399) | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10007617) | 4D perception and occupancy flow | Missing ego-motion feedback in scene models | Use scene flow relative to the ego vehicle to model how motion changes observations. | [Related](https://github.com/AutoLab-SAI-SJTU/FlowAD) [![Stars](https://img.shields.io/github/stars/AutoLab-SAI-SJTU/FlowAD?style=flat&label=%E2%98%85)](https://github.com/AutoLab-SAI-SJTU/FlowAD/stargazers) |
| [OccDriver](https://iclr.cc/virtual/2026/poster/10008686) | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10008686) | Occupancy compression and downstream uses | Behavioral uncertainty in trajectory planning | Predict occupancy flow for candidate trajectories and refine each plan using future interactions. | — |
| [PG-Occ](https://arxiv.org/abs/2510.04759) | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10007596) | 3D occupancy prediction | Small objects in sparse open-vocabulary scenes | Densify Gaussians progressively and sample features according to their shape. | [Code](https://github.com/yanchi-3dv/PG-Occ) [![Stars](https://img.shields.io/github/stars/yanchi-3dv/PG-Occ?style=flat&label=%E2%98%85)](https://github.com/yanchi-3dv/PG-Occ/stargazers) |
| [S2GO](https://iclr.cc/virtual/2026/poster/10006487) | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10006487) | 3D occupancy prediction | Dense representations slow temporal updates | Stream compact queries between frames and decode them into semantic Gaussians. | — |

## NeurIPS 2026

| Method | Venue | Task | Problem | Key idea | Code |
|---|---|---|---|---|---|
| [AdaOcc](https://openreview.net/forum?id=QlTrxoZXUR) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/152734) | Indoor and embodied occupancy | Variable sensor setups and compute budgets | Adapt geometry encoding to available observations and vary query count and decoder depth. | [Code](https://github.com/wangjl-nb/AdaOcc) [![Stars](https://img.shields.io/github/stars/wangjl-nb/AdaOcc?style=flat&label=%E2%98%85)](https://github.com/wangjl-nb/AdaOcc/stargazers) |
| [ADTT](https://openreview.net/forum?id=TVtLbFPjtb) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/152382) | Occupancy forecasting and world models | Redundant prediction of unchanged regions | Align triplanes with ego motion, predict residual changes and add them to the aligned prior. | [Partial](https://github.com/kyoran/ADTT) [![Stars](https://img.shields.io/github/stars/kyoran/ADTT?style=flat&label=%E2%98%85)](https://github.com/kyoran/ADTT/stargazers) |
| [EvoOcc](https://openreview.net/forum?id=0PrltFkr6P) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/156095) | 3D occupancy prediction | Different latencies of fast and accurate predictors | Update ego and scene states separately as asynchronous occupancy predictions arrive. | — |
| [FreeOcc (Zhang)](https://arxiv.org/abs/2611.08128) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/149840) | Occupancy forecasting and world models | Cost of separating ego motion from scene dynamics | Remove planned ego motion geometrically and solve residual flow only in uncertain regions. | [Project](https://github.com/realkris10240/FreeOcc) [![Stars](https://img.shields.io/github/stars/realkris10240/FreeOcc?style=flat&label=%E2%98%85)](https://github.com/realkris10240/FreeOcc/stargazers) |
| [OccStress](https://openreview.net/forum?id=k1vpGWtKyd) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139118) | Occupancy forecasting and world models | Propagation of temporal errors through forecasting | Inject corruptions at controlled times and evaluate perception errors separately from forecasting sensitivity. | [Code](https://github.com/InSAI-Lab/OccStress) [![Stars](https://img.shields.io/github/stars/InSAI-Lab/OccStress?style=flat&label=%E2%98%85)](https://github.com/InSAI-Lab/OccStress/stargazers) |

## CVPR 2025

| Method | Venue | Task | Problem | Key idea | Code |
|---|---|---|---|---|---|
| [GaussianFormer-2](https://arxiv.org/abs/2412.04384) | CVPR 2025 | 3D occupancy prediction | Gaussians spent on empty regions | Combine local occupancy probabilities and model semantics separately. | [Code](https://github.com/huang-yh/GaussianFormer) [![Stars](https://img.shields.io/github/stars/huang-yh/GaussianFormer?style=flat&label=%E2%98%85)](https://github.com/huang-yh/GaussianFormer/stargazers) |
| [SDG-OCC](https://openaccess.thecvf.com/content/CVPR2025/papers/Duan_SDGOCC_Semantic_and_Depth-Guided_Birds-Eye_View_Transformation_for_3D_Multimodal_CVPR_2025_paper.pdf) | CVPR 2025 | 3D occupancy prediction | Inaccurate depth estimation in image lifting | Guide the view transform with LiDAR depth and semantics, then distill fused features. | [Code](https://github.com/DzpLab/SDGOCC) [![Stars](https://img.shields.io/github/stars/DzpLab/SDGOCC?style=flat&label=%E2%98%85)](https://github.com/DzpLab/SDGOCC/stargazers) |
| [STCOcc](https://openaccess.thecvf.com/content/CVPR2025/papers/Liao_STCOcc_Sparse_Spatial-Temporal_Cascade_Renovation_for_3D_Occupancy_and_Scene_CVPR_2025_paper.pdf) | CVPR 2025 | 3D occupancy prediction | Loss of local detail in implicit spatial and temporal modeling | Refine occupied regions in stages with sparse occlusion-aware attention. | [Code](https://github.com/lzzzzzm/STCOcc) [![Stars](https://img.shields.io/github/stars/lzzzzzm/STCOcc?style=flat&label=%E2%98%85)](https://github.com/lzzzzzm/STCOcc/stargazers) |

## ICCV 2025

| Method | Venue | Task | Problem | Key idea | Code |
|---|---|---|---|---|---|
| [ALOcc](https://arxiv.org/abs/2411.07725) | ICCV 2025 | 3D occupancy prediction | Reliance on depth priors during lifting | Denoise depth during lifting and align 2D and 3D semantic prototypes. | [Code](https://github.com/cdb342/ALOcc) [![Stars](https://img.shields.io/github/stars/cdb342/ALOcc?style=flat&label=%E2%98%85)](https://github.com/cdb342/ALOcc/stargazers) |
| [CausalOcc](https://arxiv.org/abs/2509.08388) | ICCV 2025 | 3D occupancy prediction | Cascading errors in modular pipelines | Use a causal loss to control how voxel gradients reach image features. | [Project](https://github.com/cdb342/CausalOcc) [![Stars](https://img.shields.io/github/stars/cdb342/CausalOcc?style=flat&label=%E2%98%85)](https://github.com/cdb342/CausalOcc/stargazers) |
| [RIOcc](https://openaccess.thecvf.com/content/ICCV2025/papers/Fan_RIOcc_Efficient_Cross-Modal_Fusion_Transformer_with_Collaborative_Feature_Refinement_for_ICCV_2025_paper.pdf) | ICCV 2025 | 3D occupancy prediction | Occluded targets and distant information | Refine each sensor stream and fuse multiscale BEV features with attention. | — |

## ICLR 2025

| Method | Venue | Task | Problem | Key idea | Code |
|---|---|---|---|---|---|
| [DynamicCity](https://iclr.cc/virtual/2025/poster/29953) | [ICLR 2025](https://iclr.cc/virtual/2025/poster/29953) | Occupancy generation and simulation | Single-frame generation misses urban dynamics | Encode occupancy sequences into six planes and generate dynamic scenes with diffusion. | [Code](https://github.com/3DTopia/DynamicCity) [![Stars](https://img.shields.io/github/stars/3DTopia/DynamicCity?style=flat&label=%E2%98%85)](https://github.com/3DTopia/DynamicCity/stargazers) |
| [OccProphet](https://iclr.cc/virtual/2025/poster/27927) | [ICLR 2025](https://iclr.cc/virtual/2025/poster/27927) | Occupancy forecasting and world models | Training and inference cost of occupancy forecasting | Aggregate historical features with an observer, predict future states and refine them. | [Code](https://github.com/JLChen-C/OccProphet) [![Stars](https://img.shields.io/github/stars/JLChen-C/OccProphet?style=flat&label=%E2%98%85)](https://github.com/JLChen-C/OccProphet/stargazers) |
| [PreWorld](https://proceedings.iclr.cc/paper_files/paper/2025/file/9c979c7a7bcc6a791c3b492697f97e1e-Paper-Conference.pdf) | [ICLR 2025](https://iclr.cc/virtual/2025/poster/28213) | Occupancy forecasting and world models | High annotation cost for outdoor 3D scenes | Pretrain a world model with rendered 2D signals before supervised 3D fine-tuning. | [Code](https://github.com/getterupper/PreWorld) [![Stars](https://img.shields.io/github/stars/getterupper/PreWorld?style=flat&label=%E2%98%85)](https://github.com/getterupper/PreWorld/stargazers) |

## NeurIPS 2025

| Method | Venue | Task | Problem | Key idea | Code |
|---|---|---|---|---|---|
| [QuadricFormer](https://arxiv.org/abs/2506.10977) | NeurIPS 2025 | 3D occupancy prediction | Ellipsoidal shape prior limits object geometry | Learn superquadric shapes to represent objects with fewer primitives. | [Code](https://github.com/zuosc19/QuadricFormer) [![Stars](https://img.shields.io/github/stars/zuosc19/QuadricFormer?style=flat&label=%E2%98%85)](https://github.com/zuosc19/QuadricFormer/stargazers) |
| [VoxDet](https://arxiv.org/abs/2506.04623) | NeurIPS 2025 | 3D occupancy prediction | Incomplete instances and ambiguous boundaries | Derive instance offsets from voxel labels and predict them alongside semantics. | [Code](https://github.com/vita-epfl/VoxDet) [![Stars](https://img.shields.io/github/stars/vita-epfl/VoxDet?style=flat&label=%E2%98%85)](https://github.com/vita-epfl/VoxDet/stargazers) |

## AAAI 2024

| Method | Venue | Task | Problem | Key idea | Code |
|---|---|---|---|---|---|
| [RadOcc](https://arxiv.org/abs/2312.11829) | AAAI 2024 | 3D occupancy prediction | Absence of geometric priors in images | Distill rendered depth and semantics from a multimodal teacher into a camera model. | — |

## CVPR 2024

| Method | Venue | Task | Problem | Key idea | Code |
|---|---|---|---|---|---|
| [COTR](https://arxiv.org/abs/2312.01919) | CVPR 2024 | 3D occupancy prediction | Geometry lost in compressed views | Encode a compact 3D volume and decode grouped semantic masks. | [Code](https://github.com/NotACracker/COTR) [![Stars](https://img.shields.io/github/stars/NotACracker/COTR?style=flat&label=%E2%98%85)](https://github.com/NotACracker/COTR/stargazers) |
| [PanoOcc](https://arxiv.org/abs/2306.10013) | CVPR 2024 | 3D occupancy prediction | Fragmented perception of objects and background | Unify semantic and instance prediction with coarse-to-fine voxel queries. | [Code](https://github.com/Robertwyq/PanoOcc) [![Stars](https://img.shields.io/github/stars/Robertwyq/PanoOcc?style=flat&label=%E2%98%85)](https://github.com/Robertwyq/PanoOcc/stargazers) |

## ECCV 2024

| Method | Venue | Task | Problem | Key idea | Code |
|---|---|---|---|---|---|
| [GaussianFormer](https://arxiv.org/abs/2405.17429) | ECCV 2024 | 3D occupancy prediction | Dense grids ignore sparsity and object scale | Refine semantic Gaussians from images and splat them into occupancy grids. | [Code](https://github.com/huang-yh/GaussianFormer) [![Stars](https://img.shields.io/github/stars/huang-yh/GaussianFormer?style=flat&label=%E2%98%85)](https://github.com/huang-yh/GaussianFormer/stargazers) |
| [OccWorld](https://arxiv.org/abs/2311.16038) | ECCV 2024 | Occupancy forecasting and world models | Object boxes miss fine-grained scene evolution | Forecast occupancy tokens and ego motion with a temporal transformer. | [Code](https://github.com/wzzheng/OccWorld) [![Stars](https://img.shields.io/github/stars/wzzheng/OccWorld?style=flat&label=%E2%98%85)](https://github.com/wzzheng/OccWorld/stargazers) |
| [SparseOcc (Liu)](https://arxiv.org/abs/2312.17118) | ECCV 2024 | 3D occupancy prediction | Cost of dense volumes and depth-axis penalties | Decode sparse voxels with mask-guided sampling and evaluate surfaces with RayIoU. | [Code](https://github.com/MCG-NJU/SparseOcc) [![Stars](https://img.shields.io/github/stars/MCG-NJU/SparseOcc?style=flat&label=%E2%98%85)](https://github.com/MCG-NJU/SparseOcc/stargazers) |

## NeurIPS 2024

| Method | Venue | Task | Problem | Key idea | Code |
|---|---|---|---|---|---|
| [OPUS](https://proceedings.neurips.cc/paper_files/paper/2024/file/d8ca28a32c05cd3b9b0940e43720f31b-Paper-Conference.pdf) | NeurIPS 2024 | 3D occupancy prediction | Computation spent on empty voxels | Predict sets of occupied points directly with transformer queries. | [Code](https://github.com/jbwang1997/OPUS) [![Stars](https://img.shields.io/github/stars/jbwang1997/OPUS?style=flat&label=%E2%98%85)](https://github.com/jbwang1997/OPUS/stargazers) |

## CVPR 2023

| Method | Venue | Task | Problem | Key idea | Code |
|---|---|---|---|---|---|
| [TPVFormer](https://arxiv.org/abs/2302.07817) | CVPR 2023 | 3D occupancy prediction | Fine 3D structure lost in a single plane | Project points onto three perpendicular planes and sum their sampled features. | [Code](https://github.com/wzzheng/TPVFormer) [![Stars](https://img.shields.io/github/stars/wzzheng/TPVFormer?style=flat&label=%E2%98%85)](https://github.com/wzzheng/TPVFormer/stargazers) |
| [VoxFormer](https://arxiv.org/abs/2302.12251) | CVPR 2023 | Semantic scene completion | Completing hidden geometry from visible surfaces | Start with visible occupied queries and propagate their features to masked voxels. | [Code](https://github.com/NVlabs/VoxFormer) [![Stars](https://img.shields.io/github/stars/NVlabs/VoxFormer?style=flat&label=%E2%98%85)](https://github.com/NVlabs/VoxFormer/stargazers) |

## ICCV 2023

| Method | Venue | Task | Problem | Key idea | Code |
|---|---|---|---|---|---|
| [OccFormer](https://arxiv.org/abs/2304.05316) | ICCV 2023 | 3D occupancy prediction | Efficient long-range encoding of 3D volumes | Process local horizontal slices and global scene context in two paths. | [Code](https://github.com/zhangyp15/OccFormer) [![Stars](https://img.shields.io/github/stars/zhangyp15/OccFormer?style=flat&label=%E2%98%85)](https://github.com/zhangyp15/OccFormer/stargazers) |
| [SurroundOcc](https://arxiv.org/abs/2303.09551) | ICCV 2023 | 3D occupancy prediction | Objects with arbitrary shapes and classes | Lift multiscale image features into 3D and fuse multiple sweeps for dense labels. | [Code](https://github.com/weiyithu/SurroundOcc) [![Stars](https://img.shields.io/github/stars/weiyithu/SurroundOcc?style=flat&label=%E2%98%85)](https://github.com/weiyithu/SurroundOcc/stargazers) |

## CVPR 2022

| Method | Venue | Task | Problem | Key idea | Code |
|---|---|---|---|---|---|
| [MonoScene](https://arxiv.org/abs/2112.00726) | CVPR 2022 | Semantic scene completion | 3D reconstruction from one RGB image | Project image features along viewing rays and learn 3D context for completion. | [Code](https://github.com/astra-vision/MonoScene) [![Stars](https://img.shields.io/github/stars/astra-vision/MonoScene?style=flat&label=%E2%98%85)](https://github.com/astra-vision/MonoScene/stargazers) |

## ECCV 2022

| Method | Venue | Task | Problem | Key idea | Code |
|---|---|---|---|---|---|
| [BEVFormer](https://arxiv.org/abs/2203.17270) | ECCV 2022 | Related baselines | Fusion of spatial and temporal camera information | Use spatial cross-attention and temporal self-attention on BEV queries. | [Related](https://github.com/fundamentalvision/BEVFormer) [![Stars](https://img.shields.io/github/stars/fundamentalvision/BEVFormer?style=flat&label=%E2%98%85)](https://github.com/fundamentalvision/BEVFormer/stargazers) |
