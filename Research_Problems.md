# Papers by research problem

[Catalogue](README.md) · [Leaderboard](Leaderboard.md)

A paper can appear under multiple topics. Each row links directly to the paper.

[Depth ambiguity and image lifting](#depth-ambiguity-and-image-lifting) · [Depth bleeding](#depth-bleeding) · [Occlusion and invisible regions](#occlusion-and-invisible-regions) · [Class imbalance](#class-imbalance) · [Cross-modal alignment and fusion](#cross-modal-alignment-and-fusion) · [Spatial detail and geometry](#spatial-detail-and-geometry) · [Memory and computational efficiency](#memory-and-computational-efficiency) · [Temporal modeling and forecasting](#temporal-modeling-and-forecasting) · [Annotation cost and supervision](#annotation-cost-and-supervision) · [Open-vocabulary perception](#open-vocabulary-perception) · [Instance boundaries and panoptic occupancy](#instance-boundaries-and-panoptic-occupancy) · [Generalization and robustness](#generalization-and-robustness) · [Cooperative perception and communication](#cooperative-perception-and-communication)

## Depth ambiguity and image lifting

| Paper | Publication | Problem | Approach |
|---|---|---|---|
| [Dr.Occ](https://arxiv.org/abs/2603.01007) | CVPR 2026 | Geometric misalignment and spatial class imbalance | Use dense depth to align voxels and route regions to specialized experts. |
| [ShelfOcc](https://arxiv.org/abs/2511.15396) | CVPR 2026 | Geometric inconsistencies and depth bleeding | Fuse image-derived geometry and semantics into 3D pseudo-labels for occupancy training. |
| [RayLift](https://arxiv.org/abs/2612.26376) | arXiv 2026 | Rank-one lifting blurs class distinctions along a ray | Mix multiple feature heads at each depth using geometry-conditioned optimal transport before voxel aggregation. |
| [SDG-OCC](https://openaccess.thecvf.com/content/CVPR2025/papers/Duan_SDGOCC_Semantic_and_Depth-Guided_Birds-Eye_View_Transformation_for_3D_Multimodal_CVPR_2025_paper.pdf) | CVPR 2025 | Inaccurate depth estimation in image lifting | Guide the view transform with LiDAR depth and semantics, then distill fused features. |
| [ALOcc](https://arxiv.org/abs/2411.07725) | ICCV 2025 | Reliance on depth priors during lifting | Denoise depth during lifting and align 2D and 3D semantic prototypes. |
| [CausalOcc](https://arxiv.org/abs/2509.08388) | ICCV 2025 | Cascading errors in modular pipelines | Use a causal loss to control how voxel gradients reach image features. |
| [SparseOcc (Liu)](https://arxiv.org/abs/2312.17118) | ECCV 2024 | Cost of dense volumes and depth-axis penalties | Decode sparse voxels with mask-guided sampling and evaluate surfaces with RayIoU. |
| [RadOcc](https://arxiv.org/abs/2312.11829) | AAAI 2024 | Absence of geometric priors in images | Distill rendered depth and semantics from a multimodal teacher into a camera model. |
| [OccFusion (Zhang)](https://arxiv.org/abs/2403.05329) | ACCV 2024 | Ill-posed depth estimation in sensor fusion | Match images to LiDAR points directly and refine selected voxels with an active decoder. |
| [FB-OCC](https://arxiv.org/abs/2307.01492) | Report 2023 | Adapting BEV perception to 3D occupancy prediction | Combine both projections with joint depth and semantic pretraining. |

## Depth bleeding

| Paper | Publication | Problem | Approach |
|---|---|---|---|
| [ShelfOcc](https://arxiv.org/abs/2511.15396) | CVPR 2026 | Geometric inconsistencies and depth bleeding | Fuse image-derived geometry and semantics into 3D pseudo-labels for occupancy training. |
| [RayLift](https://arxiv.org/abs/2612.26376) | arXiv 2026 | Rank-one lifting blurs class distinctions along a ray | Mix multiple feature heads at each depth using geometry-conditioned optimal transport before voxel aggregation. |

## Occlusion and invisible regions

| Paper | Publication | Problem | Approach |
|---|---|---|---|
| [BeamScene](https://openreview.net/forum?id=hDLLRkfOGI) | ICLR 2027 | Sparse returns and hand-set visibility rules | Use the physical beam footprint to place points and select feature scales in one pass. |
| [CoWM-Forecast](https://arxiv.org/abs/2612.29959) | AAAI 2027 | Occluded and out-of-range regions in ego-only forecasts | Transmit compact token indices and propagate pose-aligned evidence from neighboring vehicles. |
| [ObsOcc](https://arxiv.org/abs/2612.18211) | AAAI 2027 | Ambiguity between empty and unknown space | Model interactions along each ray and accumulate evidence in a streaming voxel map. |
| [FMOcc](https://arxiv.org/abs/2507.02250) | IEEE TCSVT 2026 | Occluded and distant regions with few input frames | Recover missing features by flow matching and selectively filter triplane features to limit interference from empty space. |
| [RayLift](https://arxiv.org/abs/2612.26376) | arXiv 2026 | Rank-one lifting blurs class distinctions along a ray | Mix multiple feature heads at each depth using geometry-conditioned optimal transport before voxel aggregation. |
| [STCOcc](https://openaccess.thecvf.com/content/CVPR2025/papers/Liao_STCOcc_Sparse_Spatial-Temporal_Cascade_Renovation_for_3D_Occupancy_and_Scene_CVPR_2025_paper.pdf) | CVPR 2025 | Loss of local detail in implicit spatial and temporal modeling | Refine occupied regions in stages with sparse occlusion-aware attention. |
| [ALOcc](https://arxiv.org/abs/2411.07725) | ICCV 2025 | Reliance on depth priors during lifting | Denoise depth during lifting and align 2D and 3D semantic prototypes. |
| [RIOcc](https://openaccess.thecvf.com/content/ICCV2025/papers/Fan_RIOcc_Efficient_Cross-Modal_Fusion_Transformer_with_Collaborative_Feature_Refinement_for_ICCV_2025_paper.pdf) | ICCV 2025 | Occluded targets and distant information | Refine each sensor stream and fuse multiscale BEV features with attention. |
| [VoxFormer](https://arxiv.org/abs/2302.12251) | CVPR 2023 | Completing hidden geometry from visible surfaces | Start with visible occupied queries and propagate their features to masked voxels. |
| [MonoScene](https://arxiv.org/abs/2112.00726) | CVPR 2022 | 3D reconstruction from one RGB image | Project image features along viewing rays and learn 3D context for completion. |

## Class imbalance

| Paper | Publication | Problem | Approach |
|---|---|---|---|
| [Dr.Occ](https://arxiv.org/abs/2603.01007) | CVPR 2026 | Geometric misalignment and spatial class imbalance | Use dense depth to align voxels and route regions to specialized experts. |
| [FMC + HRW](https://arxiv.org/abs/2612.30791) | arXiv 2026 | Motion ghosting and rare feature imbalance | Compensate for motion between LiDAR sweeps and upweight rare features using hierarchical prototypes. |
| [OccFormer](https://arxiv.org/abs/2304.05316) | ICCV 2023 | Efficient long-range encoding of 3D volumes | Process local horizontal slices and global scene context in two paths. |

## Cross-modal alignment and fusion

| Paper | Publication | Problem | Approach |
|---|---|---|---|
| [RCGOcc](https://arxiv.org/abs/2612.21626) | AAAI 2027 | Uneven geometric detail and temporal misalignment | Split Gaussians by scale, compensate for motion and merge within each scale group. |
| [Gau-Occ](https://arxiv.org/abs/2603.22852) | CVPR 2026 | Cost of dense voxel or BEV tensors | Complete LiDAR geometry, seed Gaussians and sample image features at their anchors. |
| [DAOcc](https://arxiv.org/abs/2409.19972) | IEEE TCSVT 2026 | Limited supervision for fused features | Train with an auxiliary 3D detector and extend the BEV view range. |
| [STaR](https://arxiv.org/abs/2612.27906) | ACRA 2026 | Incomplete surfaces in sparse radar observations | Align radar history to ego motion, update it with a learned gate and optionally incorporate camera semantics. |
| [MAAFOcc](https://doi.org/10.1016/j.knosys.2026.116032) | KBS 2026 | Symmetric fusion and weak feature alignment | Align channels across sensors and adapt the weight of each stream to the task. |
| [EvoGauss](https://arxiv.org/abs/2612.00716) | arXiv 2026 | Structural drift in future scenes | Evolve semantic Gaussians with local rigidity constraints while predicting ego motion. |
| [SDG-OCC](https://openaccess.thecvf.com/content/CVPR2025/papers/Duan_SDGOCC_Semantic_and_Depth-Guided_Birds-Eye_View_Transformation_for_3D_Multimodal_CVPR_2025_paper.pdf) | CVPR 2025 | Inaccurate depth estimation in image lifting | Guide the view transform with LiDAR depth and semantics, then distill fused features. |
| [RIOcc](https://openaccess.thecvf.com/content/ICCV2025/papers/Fan_RIOcc_Efficient_Cross-Modal_Fusion_Transformer_with_Collaborative_Feature_Refinement_for_ICCV_2025_paper.pdf) | ICCV 2025 | Occluded targets and distant information | Refine each sensor stream and fuse multiscale BEV features with attention. |
| [OccFusion (Ming)](https://arxiv.org/abs/2403.01644) | IEEE T-IV 2025 | Sensitivity to lighting and weather | Fuse camera features with LiDAR and surround radar for robust perception. |
| [RadOcc](https://arxiv.org/abs/2312.11829) | AAAI 2024 | Absence of geometric priors in images | Distill rendered depth and semantics from a multimodal teacher into a camera model. |
| [OccFusion (Zhang)](https://arxiv.org/abs/2403.05329) | ACCV 2024 | Ill-posed depth estimation in sensor fusion | Match images to LiDAR points directly and refine selected voxels with an active decoder. |

## Spatial detail and geometry

| Paper | Publication | Problem | Approach |
|---|---|---|---|
| [BeamScene](https://openreview.net/forum?id=hDLLRkfOGI) | ICLR 2027 | Sparse returns and hand-set visibility rules | Use the physical beam footprint to place points and select feature scales in one pass. |
| [Bridge Transformer](https://openreview.net/forum?id=EVGDt0sfcF) | ICLR 2027 | Single-view errors propagated by ego-centered fusion | Refine every agent with inter-agent and local attention before decoding the ego grid. |
| [KIO-World](https://openreview.net/forum?id=JLbPhgsExJ) | ICLR 2027 | Misaligned historical sampling across forecast horizons | Share a kinematic state across time and refine anchor pose separately from point geometry. |
| [LiTE](https://openreview.net/forum?id=cJlLf6k9Vc) | ICLR 2027 | Repeated backbone calls in diffusion completion | Simulate intermediate denoising states within one backbone pass. |
| [VEOcc++](https://openreview.net/forum?id=tHkXsjjuqN) | ICLR 2027 | Online updates and offline refinement of the same map | Maintain reliable voxel features online and reuse cached observations for global refinement. |
| [VGGT-Occ](https://openreview.net/forum?id=hVrDl0zGtP) | ICLR 2027 | Projection geometry lost during cross-camera aggregation | Guide deformable attention with camera geometry and refine coarse features through gated fusion. |
| [ObsOcc](https://arxiv.org/abs/2612.18211) | AAAI 2027 | Ambiguity between empty and unknown space | Model interactions along each ray and accumulate evidence in a streaming voxel map. |
| [PaDO](https://arxiv.org/abs/2612.16394) | AAAI 2027 | Mismatch between object and voxel supervision | Update detection and occupancy queries together and feed their shared context back to images. |
| [RCGOcc](https://arxiv.org/abs/2612.21626) | AAAI 2027 | Uneven geometric detail and temporal misalignment | Split Gaussians by scale, compensate for motion and merge within each scale group. |
| [DrivePI](https://arxiv.org/abs/2512.12799) | CVPR 2026 | Fine-grained 3D outputs from multimodal language models | Decode occupancy, flow and driving actions in parallel from spatial features. |
| [Gau-Occ](https://arxiv.org/abs/2603.22852) | CVPR 2026 | Cost of dense voxel or BEV tensors | Complete LiDAR geometry, seed Gaussians and sample image features at their anchors. |
| [OccAny](https://arxiv.org/abs/2603.23502) | CVPR 2026 | Uncalibrated scenes outside the training domain | Combine segmentation cues with geometry rendered from novel views. |
| [QueryOcc](https://arxiv.org/abs/2511.17221) | CVPR 2026 | Spatial precision and scalability of 3D supervision | Sample independent space-time queries to learn continuous occupancy from sensor data. |
| [FDR-Occ](https://arxiv.org/abs/2607.03822) | ECCV 2026 | Locality bottleneck in camera-ray projection | Combine global factorized routing with local projections that preserve surface detail. |
| [StreamOcc (Moon)](https://arxiv.org/abs/2503.22087) | ECCV 2026 | Warping distortions and motion misalignment | Correct warped voxel features and inject instance features into moving regions. |
| [AdaOcc](https://openreview.net/forum?id=QlTrxoZXUR) | NeurIPS 2026 | Variable sensor setups and compute budgets | Adapt geometry encoding to available observations and vary query count and decoder depth. |
| [PG-Occ](https://arxiv.org/abs/2510.04759) | ICLR 2026 | Small objects in sparse open-vocabulary scenes | Densify Gaussians progressively and sample features according to their shape. |
| [FMOcc](https://arxiv.org/abs/2507.02250) | IEEE TCSVT 2026 | Occluded and distant regions with few input frames | Recover missing features by flow matching and selectively filter triplane features to limit interference from empty space. |
| [STaR](https://arxiv.org/abs/2612.27906) | ACRA 2026 | Incomplete surfaces in sparse radar observations | Align radar history to ego motion, update it with a learned gate and optionally incorporate camera semantics. |
| [NS-Occ](https://arxiv.org/abs/2612.44764) | arXiv 2026 | Missing interiors and false occupancy in narrow gaps | Seed interior Gaussians along surface normals and require stronger geometric evidence for ambiguous voxels. |
| [OmniNWM-fast](https://arxiv.org/abs/2612.46525) | arXiv 2026 | Scene evolution tied to a single viewpoint | Separate scene time from viewing pose and use aligned history to predict front-view occupancy and LiDAR returns. |
| [RRDrive (RiskOcc)](https://arxiv.org/abs/2609.21486) | arXiv 2026 | Compact scene registers lose trajectory-selection cues | Encode risk as tokens for candidate generation and sample the risk map along each trajectory for ranking. |
| [SPOT-Occ](https://arxiv.org/abs/2602.04240) | arXiv 2026 | Cost of dense attention over irregular sparse voxels | Select salient prototypes for each query and supervise their associations with masks during training. |
| [GaussianFormer-2](https://arxiv.org/abs/2412.04384) | CVPR 2025 | Gaussians spent on empty regions | Combine local occupancy probabilities and model semantics separately. |
| [STCOcc](https://openaccess.thecvf.com/content/CVPR2025/papers/Liao_STCOcc_Sparse_Spatial-Temporal_Cascade_Renovation_for_3D_Occupancy_and_Scene_CVPR_2025_paper.pdf) | CVPR 2025 | Loss of local detail in implicit spatial and temporal modeling | Refine occupied regions in stages with sparse occlusion-aware attention. |
| [CausalOcc](https://arxiv.org/abs/2509.08388) | ICCV 2025 | Cascading errors in modular pipelines | Use a causal loss to control how voxel gradients reach image features. |
| [QuadricFormer](https://arxiv.org/abs/2506.10977) | NeurIPS 2025 | Ellipsoidal shape prior limits object geometry | Learn superquadric shapes to represent objects with fewer primitives. |
| [VoxDet](https://arxiv.org/abs/2506.04623) | NeurIPS 2025 | Incomplete instances and ambiguous boundaries | Derive instance offsets from voxel labels and predict them alongside semantics. |
| [DynamicCity](https://iclr.cc/virtual/2025/poster/29953) | ICLR 2025 | Single-frame generation misses urban dynamics | Encode occupancy sequences into six planes and generate dynamic scenes with diffusion. |
| [COTR](https://arxiv.org/abs/2312.01919) | CVPR 2024 | Geometry lost in compressed views | Encode a compact 3D volume and decode grouped semantic masks. |
| [GaussianFormer](https://arxiv.org/abs/2405.17429) | ECCV 2024 | Dense grids ignore sparsity and object scale | Refine semantic Gaussians from images and splat them into occupancy grids. |
| [OccWorld](https://arxiv.org/abs/2311.16038) | ECCV 2024 | Object boxes miss fine-grained scene evolution | Forecast occupancy tokens and ego motion with a temporal transformer. |
| [TPVFormer](https://arxiv.org/abs/2302.07817) | CVPR 2023 | Fine 3D structure lost in a single plane | Project points onto three perpendicular planes and sum their sampled features. |
| [OccFormer](https://arxiv.org/abs/2304.05316) | ICCV 2023 | Efficient long-range encoding of 3D volumes | Process local horizontal slices and global scene context in two paths. |
| [SurroundOcc](https://arxiv.org/abs/2303.09551) | ICCV 2023 | Objects with arbitrary shapes and classes | Lift multiscale image features into 3D and fuse multiple sweeps for dense labels. |
| [FB-OCC](https://arxiv.org/abs/2307.01492) | Report 2023 | Adapting BEV perception to 3D occupancy prediction | Combine both projections with joint depth and semantic pretraining. |
| [MonoScene](https://arxiv.org/abs/2112.00726) | CVPR 2022 | 3D reconstruction from one RGB image | Project image features along viewing rays and learn 3D context for completion. |
| [LMSCNet](https://arxiv.org/abs/2008.10559) | 3DV 2020 | Multiscale completion from sparse LiDAR scans | Use a 2D backbone and lightweight 3D heads at several resolutions. |

## Memory and computational efficiency

| Paper | Publication | Problem | Approach |
|---|---|---|---|
| [BeamScene](https://openreview.net/forum?id=hDLLRkfOGI) | ICLR 2027 | Sparse returns and hand-set visibility rules | Use the physical beam footprint to place points and select feature scales in one pass. |
| [BiOcc](https://openreview.net/forum?id=cZLSlieb3M) | ICLR 2027 | Bandwidth overhead of dense occupancy transmission | Use early semantic labels to code geometry and recovered geometry to code finer labels. |
| [EvoWorld](https://openreview.net/forum?id=4D9gkWAVWM) | ICLR 2027 | Fixed-step forecasts limit temporal flexibility | Predict Gaussian shape, velocity and temporal support once for parallel queries at arbitrary times. |
| [GaussianCollab](https://openreview.net/forum?id=XGEB8y8XOp) | ICLR 2027 | Communication cost of dense features across agents | Match Gaussian anchors and transmit selected compressed semantic queries. |
| [LiTE](https://openreview.net/forum?id=cJlLf6k9Vc) | ICLR 2027 | Repeated backbone calls in diffusion completion | Simulate intermediate denoising states within one backbone pass. |
| [CoGS](https://liaex.github.io/publications/) | AAAI 2027 | Communication cost and limited supervision | Share 3D Gaussians for weakly supervised collaborative prediction (title only). |
| [StreamOcc (Wu)](https://arxiv.org/abs/2612.05243) | AAAI 2027 | Accumulated errors and fixed output timestamps | Fit a continuous Gaussian field over the forecast interval and query it at arbitrary times. |
| [Gau-Occ](https://arxiv.org/abs/2603.22852) | CVPR 2026 | Cost of dense voxel or BEV tensors | Complete LiDAR geometry, seed Gaussians and sample image features at their anchors. |
| [FDR-Occ](https://arxiv.org/abs/2607.03822) | ECCV 2026 | Locality bottleneck in camera-ray projection | Combine global factorized routing with local projections that preserve surface detail. |
| [AdaOcc](https://openreview.net/forum?id=QlTrxoZXUR) | NeurIPS 2026 | Variable sensor setups and compute budgets | Adapt geometry encoding to available observations and vary query count and decoder depth. |
| [ADTT](https://openreview.net/forum?id=TVtLbFPjtb) | NeurIPS 2026 | Redundant prediction of unchanged regions | Align triplanes with ego motion, predict residual changes and add them to the aligned prior. |
| [EvoOcc](https://openreview.net/forum?id=0PrltFkr6P) | NeurIPS 2026 | Different latencies of fast and accurate predictors | Update ego and scene states separately as asynchronous occupancy predictions arrive. |
| [FreeOcc (Zhang)](https://arxiv.org/abs/2611.08128) | NeurIPS 2026 | Cost of separating ego motion from scene dynamics | Remove planned ego motion geometrically and solve residual flow only in uncertain regions. |
| [PG-Occ](https://arxiv.org/abs/2510.04759) | ICLR 2026 | Small objects in sparse open-vocabulary scenes | Densify Gaussians progressively and sample features according to their shape. |
| [S2GO](https://iclr.cc/virtual/2026/poster/10006487) | ICLR 2026 | Dense representations slow temporal updates | Stream compact queries between frames and decode them into semantic Gaussians. |
| [DAOcc](https://arxiv.org/abs/2409.19972) | IEEE TCSVT 2026 | Limited supervision for fused features | Train with an auxiliary 3D detector and extend the BEV view range. |
| [NS-Occ](https://arxiv.org/abs/2612.44764) | arXiv 2026 | Missing interiors and false occupancy in narrow gaps | Seed interior Gaussians along surface normals and require stronger geometric evidence for ambiguous voxels. |
| [OmniNWM-fast](https://arxiv.org/abs/2612.46525) | arXiv 2026 | Scene evolution tied to a single viewpoint | Separate scene time from viewing pose and use aligned history to predict front-view occupancy and LiDAR returns. |
| [SPOT-Occ](https://arxiv.org/abs/2602.04240) | arXiv 2026 | Cost of dense attention over irregular sparse voxels | Select salient prototypes for each query and supervise their associations with masks during training. |
| [GaussianFormer-2](https://arxiv.org/abs/2412.04384) | CVPR 2025 | Gaussians spent on empty regions | Combine local occupancy probabilities and model semantics separately. |
| [RIOcc](https://openaccess.thecvf.com/content/ICCV2025/papers/Fan_RIOcc_Efficient_Cross-Modal_Fusion_Transformer_with_Collaborative_Feature_Refinement_for_ICCV_2025_paper.pdf) | ICCV 2025 | Occluded targets and distant information | Refine each sensor stream and fuse multiscale BEV features with attention. |
| [QuadricFormer](https://arxiv.org/abs/2506.10977) | NeurIPS 2025 | Ellipsoidal shape prior limits object geometry | Learn superquadric shapes to represent objects with fewer primitives. |
| [OccProphet](https://iclr.cc/virtual/2025/poster/27927) | ICLR 2025 | Training and inference cost of occupancy forecasting | Aggregate historical features with an observer, predict future states and refine them. |
| [COTR](https://arxiv.org/abs/2312.01919) | CVPR 2024 | Geometry lost in compressed views | Encode a compact 3D volume and decode grouped semantic masks. |
| [GaussianFormer](https://arxiv.org/abs/2405.17429) | ECCV 2024 | Dense grids ignore sparsity and object scale | Refine semantic Gaussians from images and splat them into occupancy grids. |
| [SparseOcc (Liu)](https://arxiv.org/abs/2312.17118) | ECCV 2024 | Cost of dense volumes and depth-axis penalties | Decode sparse voxels with mask-guided sampling and evaluate surfaces with RayIoU. |
| [OPUS](https://proceedings.neurips.cc/paper_files/paper/2024/file/d8ca28a32c05cd3b9b0940e43720f31b-Paper-Conference.pdf) | NeurIPS 2024 | Computation spent on empty voxels | Predict sets of occupied points directly with transformer queries. |
| [OccFusion (Zhang)](https://arxiv.org/abs/2403.05329) | ACCV 2024 | Ill-posed depth estimation in sensor fusion | Match images to LiDAR points directly and refine selected voxels with an active decoder. |
| [TPVFormer](https://arxiv.org/abs/2302.07817) | CVPR 2023 | Fine 3D structure lost in a single plane | Project points onto three perpendicular planes and sum their sampled features. |
| [VoxFormer](https://arxiv.org/abs/2302.12251) | CVPR 2023 | Completing hidden geometry from visible surfaces | Start with visible occupied queries and propagate their features to masked voxels. |
| [OccFormer](https://arxiv.org/abs/2304.05316) | ICCV 2023 | Efficient long-range encoding of 3D volumes | Process local horizontal slices and global scene context in two paths. |
| [FlashOcc](https://arxiv.org/abs/2311.12058) | arXiv 2023 | Memory and computation overhead of 3D voxels | Perform convolutions in BEV and reshape channels into height bins. |
| [LMSCNet](https://arxiv.org/abs/2008.10559) | 3DV 2020 | Multiscale completion from sparse LiDAR scans | Use a 2D backbone and lightweight 3D heads at several resolutions. |

## Temporal modeling and forecasting

| Paper | Publication | Problem | Approach |
|---|---|---|---|
| [EvoWorld](https://openreview.net/forum?id=4D9gkWAVWM) | ICLR 2027 | Fixed-step forecasts limit temporal flexibility | Predict Gaussian shape, velocity and temporal support once for parallel queries at arbitrary times. |
| [InfraWorld](https://openreview.net/forum?id=cdEhL4sZlE) | ICLR 2027 | Sparse local motion within a stable roadside scene | Track motion with persistent queries and update the global BEV state selectively. |
| [KIO-World](https://openreview.net/forum?id=JLbPhgsExJ) | ICLR 2027 | Misaligned historical sampling across forecast horizons | Share a kinematic state across time and refine anchor pose separately from point geometry. |
| [OccSim](https://openreview.net/forum?id=3xacAhxAf0) | ICLR 2027 | Dependence on continuous driving logs and HD maps | Roll out static geometry with rigid transforms and populate it with reactive agents. |
| [PhysDrive](https://openreview.net/forum?id=ogCWEINKKm) | ICLR 2027 | Weak supervision of intermediate driving features | Supervise internal geometry and dynamics with current and future occupancy during training. |
| [VEOcc++](https://openreview.net/forum?id=tHkXsjjuqN) | ICLR 2027 | Online updates and offline refinement of the same map | Maintain reliable voxel features online and reuse cached observations for global refinement. |
| [VGGT-Occ](https://openreview.net/forum?id=hVrDl0zGtP) | ICLR 2027 | Projection geometry lost during cross-camera aggregation | Guide deformable attention with camera geometry and refine coarse features through gated fusion. |
| [CoWM-Forecast](https://arxiv.org/abs/2612.29959) | AAAI 2027 | Occluded and out-of-range regions in ego-only forecasts | Transmit compact token indices and propagate pose-aligned evidence from neighboring vehicles. |
| [ObsOcc](https://arxiv.org/abs/2612.18211) | AAAI 2027 | Ambiguity between empty and unknown space | Model interactions along each ray and accumulate evidence in a streaming voxel map. |
| [RCGOcc](https://arxiv.org/abs/2612.21626) | AAAI 2027 | Uneven geometric detail and temporal misalignment | Split Gaussians by scale, compensate for motion and merge within each scale group. |
| [StreamOcc (Wu)](https://arxiv.org/abs/2612.05243) | AAAI 2027 | Accumulated errors and fixed output timestamps | Fit a continuous Gaussian field over the forecast interval and query it at arbitrary times. |
| [DrivePI](https://arxiv.org/abs/2512.12799) | CVPR 2026 | Fine-grained 3D outputs from multimodal language models | Decode occupancy, flow and driving actions in parallel from spatial features. |
| [StreamOcc (Moon)](https://arxiv.org/abs/2503.22087) | ECCV 2026 | Warping distortions and motion misalignment | Correct warped voxel features and inject instance features into moving regions. |
| [ADTT](https://openreview.net/forum?id=TVtLbFPjtb) | NeurIPS 2026 | Redundant prediction of unchanged regions | Align triplanes with ego motion, predict residual changes and add them to the aligned prior. |
| [EvoOcc](https://openreview.net/forum?id=0PrltFkr6P) | NeurIPS 2026 | Different latencies of fast and accurate predictors | Update ego and scene states separately as asynchronous occupancy predictions arrive. |
| [FreeOcc (Zhang)](https://arxiv.org/abs/2611.08128) | NeurIPS 2026 | Cost of separating ego motion from scene dynamics | Remove planned ego motion geometrically and solve residual flow only in uncertain regions. |
| [OccStress](https://openreview.net/forum?id=k1vpGWtKyd) | NeurIPS 2026 | Propagation of temporal errors through forecasting | Inject corruptions at controlled times and evaluate perception errors separately from forecasting sensitivity. |
| [FlowAD](https://arxiv.org/abs/2603.13399) | ICLR 2026 | Missing ego-motion feedback in scene models | Use scene flow relative to the ego vehicle to model how motion changes observations. |
| [OccDriver](https://iclr.cc/virtual/2026/poster/10008686) | ICLR 2026 | Behavioral uncertainty in trajectory planning | Predict occupancy flow for candidate trajectories and refine each plan using future interactions. |
| [S2GO](https://iclr.cc/virtual/2026/poster/10006487) | ICLR 2026 | Dense representations slow temporal updates | Stream compact queries between frames and decode them into semantic Gaussians. |
| [FMOcc](https://arxiv.org/abs/2507.02250) | IEEE TCSVT 2026 | Occluded and distant regions with few input frames | Recover missing features by flow matching and selectively filter triplane features to limit interference from empty space. |
| [STaR](https://arxiv.org/abs/2612.27906) | ACRA 2026 | Incomplete surfaces in sparse radar observations | Align radar history to ego motion, update it with a learned gate and optionally incorporate camera semantics. |
| [EvoGauss](https://arxiv.org/abs/2612.00716) | arXiv 2026 | Structural drift in future scenes | Evolve semantic Gaussians with local rigidity constraints while predicting ego motion. |
| [FMC + HRW](https://arxiv.org/abs/2612.30791) | arXiv 2026 | Motion ghosting and rare feature imbalance | Compensate for motion between LiDAR sweeps and upweight rare features using hierarchical prototypes. |
| [OmniNWM-fast](https://arxiv.org/abs/2612.46525) | arXiv 2026 | Scene evolution tied to a single viewpoint | Separate scene time from viewing pose and use aligned history to predict front-view occupancy and LiDAR returns. |
| [RoadOcc](https://arxiv.org/abs/2609.27677) | arXiv 2026 | Motion-aligned history can lack matching semantics | Use same-class evidence to choose fixed history, motion-aligned history or fresh image features at each voxel. |
| [STCOcc](https://openaccess.thecvf.com/content/CVPR2025/papers/Liao_STCOcc_Sparse_Spatial-Temporal_Cascade_Renovation_for_3D_Occupancy_and_Scene_CVPR_2025_paper.pdf) | CVPR 2025 | Loss of local detail in implicit spatial and temporal modeling | Refine occupied regions in stages with sparse occlusion-aware attention. |
| [ALOcc](https://arxiv.org/abs/2411.07725) | ICCV 2025 | Reliance on depth priors during lifting | Denoise depth during lifting and align 2D and 3D semantic prototypes. |
| [DynamicCity](https://iclr.cc/virtual/2025/poster/29953) | ICLR 2025 | Single-frame generation misses urban dynamics | Encode occupancy sequences into six planes and generate dynamic scenes with diffusion. |
| [OccProphet](https://iclr.cc/virtual/2025/poster/27927) | ICLR 2025 | Training and inference cost of occupancy forecasting | Aggregate historical features with an observer, predict future states and refine them. |
| [PreWorld](https://proceedings.iclr.cc/paper_files/paper/2025/file/9c979c7a7bcc6a791c3b492697f97e1e-Paper-Conference.pdf) | ICLR 2025 | High annotation cost for outdoor 3D scenes | Pretrain a world model with rendered 2D signals before supervised 3D fine-tuning. |
| [PanoOcc](https://arxiv.org/abs/2306.10013) | CVPR 2024 | Fragmented perception of objects and background | Unify semantic and instance prediction with coarse-to-fine voxel queries. |
| [OccWorld](https://arxiv.org/abs/2311.16038) | ECCV 2024 | Object boxes miss fine-grained scene evolution | Forecast occupancy tokens and ego motion with a temporal transformer. |
| [RenderOcc](https://arxiv.org/abs/2309.09502) | ICRA 2024 | Sparse viewpoints for 2D rendering supervision | Sample auxiliary rays from adjacent frames to supervise volume rendering. |
| [BEVFormer](https://arxiv.org/abs/2203.17270) | ECCV 2022 | Fusion of spatial and temporal camera information | Use spatial cross-attention and temporal self-attention on BEV queries. |

## Annotation cost and supervision

| Paper | Publication | Problem | Approach |
|---|---|---|---|
| [OccSim](https://openreview.net/forum?id=3xacAhxAf0) | ICLR 2027 | Dependence on continuous driving logs and HD maps | Roll out static geometry with rigid transforms and populate it with reactive agents. |
| [PhysDrive](https://openreview.net/forum?id=ogCWEINKKm) | ICLR 2027 | Weak supervision of intermediate driving features | Supervise internal geometry and dynamics with current and future occupancy during training. |
| [Sim2Occ](https://openreview.net/forum?id=a7NQGF5DNR) | ICLR 2027 | Limited scale of supervised indoor data | Align rendered views with synthetic occupancy labels for pretraining and transfer. |
| [CoGS](https://liaex.github.io/publications/) | AAAI 2027 | Communication cost and limited supervision | Share 3D Gaussians for weakly supervised collaborative prediction (title only). |
| [QueryOcc](https://arxiv.org/abs/2511.17221) | CVPR 2026 | Spatial precision and scalability of 3D supervision | Sample independent space-time queries to learn continuous occupancy from sensor data. |
| [ShelfOcc](https://arxiv.org/abs/2511.15396) | CVPR 2026 | Geometric inconsistencies and depth bleeding | Fuse image-derived geometry and semantics into 3D pseudo-labels for occupancy training. |
| [DAOcc](https://arxiv.org/abs/2409.19972) | IEEE TCSVT 2026 | Limited supervision for fused features | Train with an auxiliary 3D detector and extend the BEV view range. |
| [FMC + HRW](https://arxiv.org/abs/2612.30791) | arXiv 2026 | Motion ghosting and rare feature imbalance | Compensate for motion between LiDAR sweeps and upweight rare features using hierarchical prototypes. |
| [PreWorld](https://proceedings.iclr.cc/paper_files/paper/2025/file/9c979c7a7bcc6a791c3b492697f97e1e-Paper-Conference.pdf) | ICLR 2025 | High annotation cost for outdoor 3D scenes | Pretrain a world model with rendered 2D signals before supervised 3D fine-tuning. |
| [SfmOcc](https://ieeexplore.ieee.org/document/10947319/) | IEEE RA-L 2025 | Dependence on manual or LiDAR labels | Build pseudo-labels from multi-view geometry and open-vocabulary semantic maps. |
| [RenderOcc](https://arxiv.org/abs/2309.09502) | ICRA 2024 | Sparse viewpoints for 2D rendering supervision | Sample auxiliary rays from adjacent frames to supervise volume rendering. |
| [SurroundOcc](https://arxiv.org/abs/2303.09551) | ICCV 2023 | Objects with arbitrary shapes and classes | Lift multiscale image features into 3D and fuse multiple sweeps for dense labels. |

## Open-vocabulary perception

| Paper | Publication | Problem | Approach |
|---|---|---|---|
| [PG-Occ](https://arxiv.org/abs/2510.04759) | ICLR 2026 | Small objects in sparse open-vocabulary scenes | Densify Gaussians progressively and sample features according to their shape. |
| [FMC + HRW](https://arxiv.org/abs/2612.30791) | arXiv 2026 | Motion ghosting and rare feature imbalance | Compensate for motion between LiDAR sweeps and upweight rare features using hierarchical prototypes. |
| [NS-Occ](https://arxiv.org/abs/2612.44764) | arXiv 2026 | Missing interiors and false occupancy in narrow gaps | Seed interior Gaussians along surface normals and require stronger geometric evidence for ambiguous voxels. |
| [SfmOcc](https://ieeexplore.ieee.org/document/10947319/) | IEEE RA-L 2025 | Dependence on manual or LiDAR labels | Build pseudo-labels from multi-view geometry and open-vocabulary semantic maps. |

## Instance boundaries and panoptic occupancy

| Paper | Publication | Problem | Approach |
|---|---|---|---|
| [InfraWorld](https://openreview.net/forum?id=cdEhL4sZlE) | ICLR 2027 | Sparse local motion within a stable roadside scene | Track motion with persistent queries and update the global BEV state selectively. |
| [PaDO](https://arxiv.org/abs/2612.16394) | AAAI 2027 | Mismatch between object and voxel supervision | Update detection and occupancy queries together and feed their shared context back to images. |
| [OccDriver](https://iclr.cc/virtual/2026/poster/10008686) | ICLR 2026 | Behavioral uncertainty in trajectory planning | Predict occupancy flow for candidate trajectories and refine each plan using future interactions. |
| [RoadOcc](https://arxiv.org/abs/2609.27677) | arXiv 2026 | Motion-aligned history can lack matching semantics | Use same-class evidence to choose fixed history, motion-aligned history or fresh image features at each voxel. |
| [RRDrive (RiskOcc)](https://arxiv.org/abs/2609.21486) | arXiv 2026 | Compact scene registers lose trajectory-selection cues | Encode risk as tokens for candidate generation and sample the risk map along each trajectory for ranking. |
| [VoxDet](https://arxiv.org/abs/2506.04623) | NeurIPS 2025 | Incomplete instances and ambiguous boundaries | Derive instance offsets from voxel labels and predict them alongside semantics. |
| [PanoOcc](https://arxiv.org/abs/2306.10013) | CVPR 2024 | Fragmented perception of objects and background | Unify semantic and instance prediction with coarse-to-fine voxel queries. |
| [SparseOcc (Liu)](https://arxiv.org/abs/2312.17118) | ECCV 2024 | Cost of dense volumes and depth-axis penalties | Decode sparse voxels with mask-guided sampling and evaluate surfaces with RayIoU. |

## Generalization and robustness

| Paper | Publication | Problem | Approach |
|---|---|---|---|
| [Sim2Occ](https://openreview.net/forum?id=a7NQGF5DNR) | ICLR 2027 | Limited scale of supervised indoor data | Align rendered views with synthetic occupancy labels for pretraining and transfer. |
| [OccAny](https://arxiv.org/abs/2603.23502) | CVPR 2026 | Uncalibrated scenes outside the training domain | Combine segmentation cues with geometry rendered from novel views. |
| [AdaOcc](https://openreview.net/forum?id=QlTrxoZXUR) | NeurIPS 2026 | Variable sensor setups and compute budgets | Adapt geometry encoding to available observations and vary query count and decoder depth. |
| [OccStress](https://openreview.net/forum?id=k1vpGWtKyd) | NeurIPS 2026 | Propagation of temporal errors through forecasting | Inject corruptions at controlled times and evaluate perception errors separately from forecasting sensitivity. |
| [OccFusion (Ming)](https://arxiv.org/abs/2403.01644) | IEEE T-IV 2025 | Sensitivity to lighting and weather | Fuse camera features with LiDAR and surround radar for robust perception. |

## Cooperative perception and communication

| Paper | Publication | Problem | Approach |
|---|---|---|---|
| [BiOcc](https://openreview.net/forum?id=cZLSlieb3M) | ICLR 2027 | Bandwidth overhead of dense occupancy transmission | Use early semantic labels to code geometry and recovered geometry to code finer labels. |
| [Bridge Transformer](https://openreview.net/forum?id=EVGDt0sfcF) | ICLR 2027 | Single-view errors propagated by ego-centered fusion | Refine every agent with inter-agent and local attention before decoding the ego grid. |
| [GaussianCollab](https://openreview.net/forum?id=XGEB8y8XOp) | ICLR 2027 | Communication cost of dense features across agents | Match Gaussian anchors and transmit selected compressed semantic queries. |
| [CoGS](https://liaex.github.io/publications/) | AAAI 2027 | Communication cost and limited supervision | Share 3D Gaussians for weakly supervised collaborative prediction (title only). |
| [CoWM-Forecast](https://arxiv.org/abs/2612.29959) | AAAI 2027 | Occluded and out-of-range regions in ego-only forecasts | Transmit compact token indices and propagate pose-aligned evidence from neighboring vehicles. |
