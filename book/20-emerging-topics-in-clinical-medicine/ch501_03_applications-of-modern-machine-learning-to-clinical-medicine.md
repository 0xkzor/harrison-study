<!-- Harrison's Principles of Internal Medicine, 22nd ed. Chapter 501: Machine Learning and Augmented Intelligence in Clinical Medicine. Part 3 of 6. Book text only (see CLAUDE_INSTRUCTIONS.md). -->
<!-- continues from ch501_02_concepts-of-machine-learning.md -->

## APPLICATIONS OF MODERN MACHINE LEARNING TO CLINICAL MEDICINE

[p. 3972]

Two major classes of applications have dominated recent machine learning applications in medicine: computer vision and natural language processing. We review some of the recent applications below, highlighting the breadth of problems across clinical specialties being tackled and some emerging new directions.

<!-- float -->
[p. 3973]

![FIGURE 501-3](../../images/20-emerging-topics-in-clinical-medicine/ch501_p4016_fig501-3.png)

FIGURE 501-3 Deep learning models learn rich hierarchical representations. Visualization of what a convolutional neural network “sees” as it is processing images of common objects from the ImageNet dataset. The initial layers learn low-level features like edges, and the higher layers learn patterns and objects. (Reproduced from distill. pub by C Olah et al: Feature visualization. Distill, 2017. https://distill.pub/2017/feature-visualization/.)

Description (added): none written. Open the picture to see the figure.
<!-- /float -->

[p. 3972]

### COMPUTER VISION

[p. 3973]

Medical computer vision applications have been dominant in the medical machine learning literature over the past decade. Convolutional neural networks and newer vision transformer (ViT) models are well-suited to exploit the spatial structure in medical imaging data and are able to learn detailed representations of input images, yielding systems that often perform on par with or better than expert physicians at select tasks. A well-known application of convolutional neural networks for medical imaging was published by Gulshan and colleagues in the journal JAMA in 2016. The authors trained a convolutional neural network using 128,175 ophthalmologist-labeled retinal fundus photographs to develop an automated diabetic retinopathy detection system, achieving performance on par with expert ophthalmologists, with an AUC of 0.99 in two separate validation datasets. In a separate study by De Fauw and colleagues, 14,884 three-dimensional retinal optical coherence tomography scans were used to train a deep learning model that could make referral suggestions and performed with an accuracy at or superior to eight clinical experts who graded the same scans, with an AUC in test data >0.99 for urgent referral versus other referrals. Some machine learning applications in ophthalmology have already received approval from the U.S. Food and Drug Administration including the IDx-DR “device” to classify more than mild diabetic retinopathy.

<!-- float -->
[p. 3973]

![picture of TABLE 501-3](../../images/20-emerging-topics-in-clinical-medicine/ch501_p4016_table501-3.png)

**TABLE 501-3 Practical Concepts for Training a Deep Learning Model**

| CONCEPT | DEFINITION | EXAMPLES |
|---|---|---|
| Loss function | Mathematical function that quantifies discrepancy between predicted label and true label | Cross-entropy, quadratic, 0–1 |
| Back-propagation | Algorithm to compute the direction of the loss function with respect to changes in the adjustable weights (“gradient”) | — |
| Graphics processing unit (GPU) | Specialized computer hardware to speed up the many matrix calculations involved in training a neural network | NVIDIA Tesla H100 |
| Train-test split | How data are divided to ensure fair estimates of model performance after training | 70% training, 30% test |
| Area under the receiver operating characteristic curve (AUC) | Common performance metric for evaluating binary classification models; 0.5 = random, 1.0 = perfect | — |
| Deep learning framework | Computational framework for efficiently performing matrix (tensor) calculations for training deep learning models | TensorFlow, PyTorch, Keras |
<!-- /float -->

Outside of ophthalmology, computer vision applications have been numerous across the many other specialties that rely on imaging data. For example, dermatologist-level classification of skin cancer was achieved in a study by Esteva and colleagues published in Nature in 2017. The authors trained a convolutional neural network to distinguish between keratinocyte carcinomas and benign seborrheic keratoses as well as between malignant melanomas and benign nevi. The authors concluded that the model performed at the level of the 21 board-certified dermatologists against which it was tested.

The uses of machine learning models in radiology are numerous as well, with applications including the detection of pneumonia from chest x-rays, identification of pancreatic cancer from computed tomography scans, and fast, automated segmentation of cardiac structures from cardiac magnetic resonance imaging as well as echocardiography.

Specialized deep learning architectures such as the U-Net architecture by Ronneberger and colleagues have become especially popular in the medical computer vision community. Architectures are often designed for specific imaging tasks (e.g., image segmentation) or specialized data types (e.g., three-dimensional images or videos). New frontiers of computer vision research in medicine include semi-supervised learning approaches to take advantage of extensive unlabeled data available at hospitals, particularly given the practical difficulty and cost for an individual researcher to obtain large expert-labeled datasets, and multimodal learning, where machine learning algorithms learn to reason simultaneously over different types of data (e.g., images and text).
