# Papers by research problem

[Catalogue](README.md) · [Leaderboard](Leaderboard.md)

A paper can appear under multiple topics. Each row links directly to the paper.

[Depth ambiguity and image lifting](#depth-ambiguity-and-image-lifting) · [Depth bleeding](#depth-bleeding) · [Occlusion and invisible regions](#occlusion-and-invisible-regions) · [Class imbalance](#class-imbalance) · [Cross-modal alignment and fusion](#cross-modal-alignment-and-fusion) · [Spatial detail and geometry](#spatial-detail-and-geometry) · [Memory and computational efficiency](#memory-and-computational-efficiency) · [Temporal modeling and forecasting](#temporal-modeling-and-forecasting) · [Annotation cost and supervision](#annotation-cost-and-supervision) · [Open-vocabulary perception](#open-vocabulary-perception) · [Instance boundaries and panoptic occupancy](#instance-boundaries-and-panoptic-occupancy) · [Generalization and robustness](#generalization-and-robustness)

## Depth ambiguity and image lifting

| Paper | Publication | Problem | Approach |
|---|---|---|---|
| [Dr.Occ](https://arxiv.org/abs/2603.01007) | CVPR 2026 | Geometric misalignment and spatial class imbalance | Use dense depth to align voxels and route regions to specialized experts. |
| [ShelfOcc](https://arxiv.org/abs/2511.15396) | CVPR 2026 | Geometric inconsistencies and depth bleeding | Fuse image-derived geometry and semantics into 3D pseudo-labels for occupancy training. |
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

## Occlusion and invisible regions

| Paper | Publication | Problem | Approach |
|---|---|---|---|
| [STCOcc](https://openaccess.thecvf.com/content/CVPR2025/papers/Liao_STCOcc_Sparse_Spatial-Temporal_Cascade_Renovation_for_3D_Occupancy_and_Scene_CVPR_2025_paper.pdf) | CVPR 2025 | Loss of local detail in implicit spatial and temporal modeling | Refine occupied regions in stages with sparse occlusion-aware attention. |
| [ALOcc](https://arxiv.org/abs/2411.07725) | ICCV 2025 | Reliance on depth priors during lifting | Denoise depth during lifting and align 2D and 3D semantic prototypes. |
| [RIOcc](https://openaccess.thecvf.com/content/ICCV2025/papers/Fan_RIOcc_Efficient_Cross-Modal_Fusion_Transformer_with_Collaborative_Feature_Refinement_for_ICCV_2025_paper.pdf) | ICCV 2025 | Occluded targets and distant information | Refine each sensor stream and fuse multiscale BEV features with attention. |
| [VoxFormer](https://arxiv.org/abs/2302.12251) | CVPR 2023 | Completing hidden geometry from visible surfaces | Start with visible occupied queries and propagate their features to masked voxels. |
| [MonoScene](https://arxiv.org/abs/2112.00726) | CVPR 2022 | 3D reconstruction from one RGB image | Project image features along viewing rays and learn 3D context for completion. |

## Class imbalance

| Paper | Publication | Problem | Approach |
|---|---|---|---|
| [Dr.Occ](https://arxiv.org/abs/2603.01007) | CVPR 2026 | Geometric misalignment and spatial class imbalance | Use dense depth to align voxels and route regions to specialized experts. |
| [OccFormer](https://arxiv.org/abs/2304.05316) | ICCV 2023 | Efficient long-range encoding of 3D volumes | Process local horizontal slices and global scene context in two paths. |

## Cross-modal alignment and fusion

| Paper | Publication | Problem | Approach |
|---|---|---|---|
| [Gau-Occ](https://arxiv.org/abs/2603.22852) | CVPR 2026 | Cost of dense voxel or BEV tensors | Complete LiDAR geometry, seed Gaussians and sample image features at their anchors. |
| [DAOcc](https://arxiv.org/abs/2409.19972) | IEEE TCSVT 2026 | Limited supervision for fused features | Train with an auxiliary 3D detector and extend the BEV view range. |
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
| [DrivePI](https://arxiv.org/abs/2512.12799) | CVPR 2026 | Fine-grained 3D outputs from multimodal language models | Decode occupancy, flow and driving actions in parallel from spatial features. |
| [Gau-Occ](https://arxiv.org/abs/2603.22852) | CVPR 2026 | Cost of dense voxel or BEV tensors | Complete LiDAR geometry, seed Gaussians and sample image features at their anchors. |
| [OccAny](https://arxiv.org/abs/2603.23502) | CVPR 2026 | Uncalibrated scenes outside the training domain | Combine segmentation cues with geometry rendered from novel views. |
| [QueryOcc](https://arxiv.org/abs/2511.17221) | CVPR 2026 | Spatial precision and scalability of 3D supervision | Sample independent space-time queries to learn continuous occupancy from sensor data. |
| [FDR-Occ](https://arxiv.org/abs/2607.03822) | ECCV 2026 | Locality bottleneck in camera-ray projection | Combine global factorized routing with local projections that preserve surface detail. |
| [StreamOcc](https://arxiv.org/abs/2503.22087) | ECCV 2026 | Warping distortions and motion misalignment | Correct warped voxel features and inject instance features into moving regions. |
| [PG-Occ](https://arxiv.org/abs/2510.04759) | ICLR 2026 | Small objects in sparse open-vocabulary scenes | Densify Gaussians progressively and sample features according to their shape. |
| [GaussianFormer-2](https://arxiv.org/abs/2412.04384) | CVPR 2025 | Gaussians spent on empty regions | Combine local occupancy probabilities and model semantics separately. |
| [STCOcc](https://openaccess.thecvf.com/content/CVPR2025/papers/Liao_STCOcc_Sparse_Spatial-Temporal_Cascade_Renovation_for_3D_Occupancy_and_Scene_CVPR_2025_paper.pdf) | CVPR 2025 | Loss of local detail in implicit spatial and temporal modeling | Refine occupied regions in stages with sparse occlusion-aware attention. |
| [CausalOcc](https://arxiv.org/abs/2509.08388) | ICCV 2025 | Cascading errors in modular pipelines | Use a causal loss to control how voxel gradients reach image features. |
| [QuadricFormer](https://arxiv.org/abs/2506.10977) | NeurIPS 2025 | Ellipsoidal shape prior limits object geometry | Learn superquadric shapes to represent objects with fewer primitives. |
| [VoxDet](https://arxiv.org/abs/2506.04623) | NeurIPS 2025 | Incomplete instances and ambiguous boundaries | Derive instance offsets from voxel labels and predict them alongside semantics. |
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
| [Gau-Occ](https://arxiv.org/abs/2603.22852) | CVPR 2026 | Cost of dense voxel or BEV tensors | Complete LiDAR geometry, seed Gaussians and sample image features at their anchors. |
| [FDR-Occ](https://arxiv.org/abs/2607.03822) | ECCV 2026 | Locality bottleneck in camera-ray projection | Combine global factorized routing with local projections that preserve surface detail. |
| [PG-Occ](https://arxiv.org/abs/2510.04759) | ICLR 2026 | Small objects in sparse open-vocabulary scenes | Densify Gaussians progressively and sample features according to their shape. |
| [DAOcc](https://arxiv.org/abs/2409.19972) | IEEE TCSVT 2026 | Limited supervision for fused features | Train with an auxiliary 3D detector and extend the BEV view range. |
| [GaussianFormer-2](https://arxiv.org/abs/2412.04384) | CVPR 2025 | Gaussians spent on empty regions | Combine local occupancy probabilities and model semantics separately. |
| [RIOcc](https://openaccess.thecvf.com/content/ICCV2025/papers/Fan_RIOcc_Efficient_Cross-Modal_Fusion_Transformer_with_Collaborative_Feature_Refinement_for_ICCV_2025_paper.pdf) | ICCV 2025 | Occluded targets and distant information | Refine each sensor stream and fuse multiscale BEV features with attention. |
| [QuadricFormer](https://arxiv.org/abs/2506.10977) | NeurIPS 2025 | Ellipsoidal shape prior limits object geometry | Learn superquadric shapes to represent objects with fewer primitives. |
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
| [DrivePI](https://arxiv.org/abs/2512.12799) | CVPR 2026 | Fine-grained 3D outputs from multimodal language models | Decode occupancy, flow and driving actions in parallel from spatial features. |
| [StreamOcc](https://arxiv.org/abs/2503.22087) | ECCV 2026 | Warping distortions and motion misalignment | Correct warped voxel features and inject instance features into moving regions. |
| [FlowAD](https://arxiv.org/abs/2603.13399) | ICLR 2026 | Missing ego-motion feedback in scene models | Use scene flow relative to the ego vehicle to model how motion changes observations. |
| [EvoGauss](https://arxiv.org/abs/2612.00716) | arXiv 2026 | Structural drift in future scenes | Evolve semantic Gaussians with local rigidity constraints while predicting ego motion. |
| [STCOcc](https://openaccess.thecvf.com/content/CVPR2025/papers/Liao_STCOcc_Sparse_Spatial-Temporal_Cascade_Renovation_for_3D_Occupancy_and_Scene_CVPR_2025_paper.pdf) | CVPR 2025 | Loss of local detail in implicit spatial and temporal modeling | Refine occupied regions in stages with sparse occlusion-aware attention. |
| [ALOcc](https://arxiv.org/abs/2411.07725) | ICCV 2025 | Reliance on depth priors during lifting | Denoise depth during lifting and align 2D and 3D semantic prototypes. |
| [PreWorld](https://proceedings.iclr.cc/paper_files/paper/2025/file/9c979c7a7bcc6a791c3b492697f97e1e-Paper-Conference.pdf) | ICLR 2025 | High annotation cost for outdoor 3D scenes | Pretrain a world model with rendered 2D signals before supervised 3D fine-tuning. |
| [PanoOcc](https://arxiv.org/abs/2306.10013) | CVPR 2024 | Fragmented perception of objects and background | Unify semantic and instance prediction with coarse-to-fine voxel queries. |
| [OccWorld](https://arxiv.org/abs/2311.16038) | ECCV 2024 | Object boxes miss fine-grained scene evolution | Forecast occupancy tokens and ego motion with a temporal transformer. |
| [RenderOcc](https://arxiv.org/abs/2309.09502) | ICRA 2024 | Sparse viewpoints for 2D rendering supervision | Sample auxiliary rays from adjacent frames to supervise volume rendering. |
| [BEVFormer](https://arxiv.org/abs/2203.17270) | ECCV 2022 | Fusion of spatial and temporal camera information | Use spatial cross-attention and temporal self-attention on BEV queries. |

## Annotation cost and supervision

| Paper | Publication | Problem | Approach |
|---|---|---|---|
| [QueryOcc](https://arxiv.org/abs/2511.17221) | CVPR 2026 | Spatial precision and scalability of 3D supervision | Sample independent space-time queries to learn continuous occupancy from sensor data. |
| [ShelfOcc](https://arxiv.org/abs/2511.15396) | CVPR 2026 | Geometric inconsistencies and depth bleeding | Fuse image-derived geometry and semantics into 3D pseudo-labels for occupancy training. |
| [DAOcc](https://arxiv.org/abs/2409.19972) | IEEE TCSVT 2026 | Limited supervision for fused features | Train with an auxiliary 3D detector and extend the BEV view range. |
| [PreWorld](https://proceedings.iclr.cc/paper_files/paper/2025/file/9c979c7a7bcc6a791c3b492697f97e1e-Paper-Conference.pdf) | ICLR 2025 | High annotation cost for outdoor 3D scenes | Pretrain a world model with rendered 2D signals before supervised 3D fine-tuning. |
| [SfmOcc](https://ieeexplore.ieee.org/document/10947319/) | IEEE RA-L 2025 | Dependence on manual or LiDAR labels | Build pseudo-labels from multi-view geometry and open-vocabulary semantic maps. |
| [RenderOcc](https://arxiv.org/abs/2309.09502) | ICRA 2024 | Sparse viewpoints for 2D rendering supervision | Sample auxiliary rays from adjacent frames to supervise volume rendering. |
| [SurroundOcc](https://arxiv.org/abs/2303.09551) | ICCV 2023 | Objects with arbitrary shapes and classes | Lift multiscale image features into 3D and fuse multiple sweeps for dense labels. |

## Open-vocabulary perception

| Paper | Publication | Problem | Approach |
|---|---|---|---|
| [PG-Occ](https://arxiv.org/abs/2510.04759) | ICLR 2026 | Small objects in sparse open-vocabulary scenes | Densify Gaussians progressively and sample features according to their shape. |
| [SfmOcc](https://ieeexplore.ieee.org/document/10947319/) | IEEE RA-L 2025 | Dependence on manual or LiDAR labels | Build pseudo-labels from multi-view geometry and open-vocabulary semantic maps. |

## Instance boundaries and panoptic occupancy

| Paper | Publication | Problem | Approach |
|---|---|---|---|
| [VoxDet](https://arxiv.org/abs/2506.04623) | NeurIPS 2025 | Incomplete instances and ambiguous boundaries | Derive instance offsets from voxel labels and predict them alongside semantics. |
| [PanoOcc](https://arxiv.org/abs/2306.10013) | CVPR 2024 | Fragmented perception of objects and background | Unify semantic and instance prediction with coarse-to-fine voxel queries. |
| [SparseOcc (Liu)](https://arxiv.org/abs/2312.17118) | ECCV 2024 | Cost of dense volumes and depth-axis penalties | Decode sparse voxels with mask-guided sampling and evaluate surfaces with RayIoU. |

## Generalization and robustness

| Paper | Publication | Problem | Approach |
|---|---|---|---|
| [OccAny](https://arxiv.org/abs/2603.23502) | CVPR 2026 | Uncalibrated scenes outside the training domain | Combine segmentation cues with geometry rendered from novel views. |
| [OccFusion (Ming)](https://arxiv.org/abs/2403.01644) | IEEE T-IV 2025 | Sensitivity to lighting and weather | Fuse camera features with LiDAR and surround radar for robust perception. |
