<!-- Harrison's Principles of Internal Medicine, 22nd ed. Chapter 501: Machine Learning and Augmented Intelligence in Clinical Medicine. Part 2 of 6. Book text only (see CLAUDE_INSTRUCTIONS.md). -->
<!-- continues from ch501_01_501-machine-learning-and-augmented-intelligence-in-clinical-.md -->

## CONCEPTS OF MACHINE LEARNING

[p. 3970]

### TYPES OF MACHINE LEARNING

Many physicians will be familiar with the major types of machine learning methods from methodologic counterparts discussed in the context of “traditional” statistical and epidemiologic modeling. In the current machine learning and epidemiology literature, much confusion arises over whether a method “belongs” in one camp or the other. More is gained by focusing on the computational and statistical connections, particularly in understanding how new machine learning methods compare to familiar clinical risk stratification approaches.

Broadly, there are four major types of machine learning with applications to clinical medicine: (1) supervised learning, (2) unsupervised learning, (3) semi-supervised learning, and (4) reinforcement learning. The four subfields of machine learning differ from one another in both their objectives and the degree to which algorithms have access to labeled examples from which to learn (Fig. 501-1). All four subfields have roots tracing back decades with classical examples and modern counterparts (Table 501-1).

Until recently, supervised machine learning approaches have dominated the medical literature. In supervised learning, paired input and labeled output examples are provided together to a machine learning algorithm that learns what combination of (potentially millions) of parameters optimizes a function that predicts output from input. The goal is to learn robust functions that work well with unseen data. If this setting is familiar, it is because clinical researchers often use well-known traditional statistical approaches like linear and logistic regression to achieve the same goal. For example, clinical risk scores, such as the American College of Cardiology (ACC)/American Heart Association (AHA) Atherosclerotic Cardiovascular Disease (ASCVD) Pooled Cohort Risk Equations or the Framingham Risk Score, are based on fitting models with paired input data (e.g., age, sex, total cholesterol, smoking status) and labeled output data (e.g., first occurrence of nonfatal myocardial infarction, coronary heart disease death, or fatal or nonfatal stroke). Contemporary deep learning methods can learn flexible representations of raw input data as opposed to relying on expert-identified features (Table 501-1). A contemporary clinical example of supervised machine learning with convolutional neural networks is the histopathologic detection of lymph node metastases in breast cancer patients (Table 501-1).

<!-- float -->
[p. 3971]

![FIGURE 501-1](../../images/20-emerging-topics-in-clinical-medicine/ch501_p4014_fig501-1.png)

FIGURE 501-1. The subfields of machine learning differ in their access to labeled examples. In supervised learning (left), the learning algorithm uses labeled output examples (red, blue) to learn a classifier for determining whether a new unlabeled data point is red or blue. Unsupervised learning methods (right) do not use labels but, rather, identify structure present in the data. Semi-supervised learning methods (center) have access to both unlabeled and labeled examples; the unlabeled data help learn a classifier with fewer labeled examples. (Reproduced with permission from Luke Melas-Kyriazi.)

Description (added): none written. Open the picture to see the figure.
<!-- /float -->

[p. 3971] The three remaining types of machine learning have not been as widely applied to clinical problems, but this has started to shift in recent years. These methods include unsupervised learning, semi-supervised learning, and reinforcement learning. Unsupervised learning, in contrast to supervised learning, encompasses methods that use unlabeled input data, where the goal is to discover the “structure” present in the data. A researcher may use unsupervised methods to determine whether or not their data lie on a low-dimensional “manifold” that is “embedded” in a higher-dimensional space (where dimensions here refer to the number or size of the collected elements or features of a sample or system). For example, a researcher may obtain gene expression measurements from >20,000 protein-coding genes for a large group of asthma patients and then “project” (and thereby reduce the dimensionality of) each patient into a lower-dimensional space to visualize and understand structure present in the dataset or may group asthma patients by similarity across all gene expression values. Classical linear methods include principal components analysis (PCA) and contemporary nonlinear approaches include uniform manifold approximation and projection (UMAP) (Table 501-1). Another example of unsupervised learning (or more precisely, self-supervised learning) is the pretraining process for LLMs such as ChatGPT, where massive text corpora are used to teach the model to predict the next word (Table 501-1), a task that is simple to describe but, when coupled with downstream processes to fine-tune model outputs, leads to powerful emergent behavior of these models. Semi-supervised learning is a hybrid between supervised and unsupervised learning, with methods that use both labeled data and unlabeled data. These algorithms exploit the (often low-dimensional) structure of unlabeled data to learn better models than may be possible in a purely supervised setting where labeled data may be scarce. Finally, reinforcement learning is a distinct subfield of machine learning that focuses on optimizing the iterative decision-making of an “agent” that is equipped with a cumulative “reward” function and, thus, must navigate a trade-off between exploration and exploitation of its environment. This is distinct from the other three subfields of machine learning where the entire learning signal (i.e., dataset) is presented at once. This approach to learning has been successful in teaching computers to play games at world-expert levels (e.g., Google’s AlphaGo Zero).

### MODERN MEDICAL MACHINE LEARNING

The modern machine learning toolkit includes methods that differ substantially in their complexity and ability to learn directly from raw data (Table 501-2). “Traditional” statistical methods such a linear and logistic regression remain vital and often serve at minimum as useful and interpretable baselines, but often provide much more. Generalizations of these approaches as well as many other methods have been developed to learn complicated functions including highly nonlinear relationships. For example, models such as gradient boosted trees (Table 501-2) often achieve excellent performance with tabular data that lack the spatial or temporal structure that newer deep learning methods can exploit.

Modern deep learning models can learn rich and flexible representations of raw clinical data. The building blocks of these models are simple artificial “neurons,” often arranged into layers (Fig. 501-2). Each neuron accepts input from neurons in a preceding layer, computes a weighted sum of these inputs, and applies a nonlinear function to the weighted sum (Fig. 501-2).

<!-- float -->
[p. 3971]

![picture of TABLE 501-1](../../images/20-emerging-topics-in-clinical-medicine/ch501_p4014_table501-1.png)

**TABLE 501-1 Types of Machine Learning and Clinical Examples**

| SUBFIELD OF MACHINE LEARNING | DEFINITION | CLASSIC EXAMPLE | CONTEMPORARY EXAMPLE | CLINICAL EXAMPLE |
|---|---|---|---|---|
| Supervised learning | Methods that use paired input and labeled output examples to learn a generalizable function that predicts output labels from input | Logistic regression | Convolutional neural network (CNN) | Histopathologic detection of lymph node metastases in breast cancer patients |
| Unsupervised learning | Methods that use unlabeled input data to discover data structure and learn efficient representations for data (e.g., clustering, dimensionality reduction) | Principle components analysis (PCA) | Pre-training of large language models (LLMs) | Visualizing structure in gene expression levels and grouping asthma patients into distinct molecular clusters; learning medical knowledge from large-scale text corpora |
| Semi-supervised learning | Methods that use both unlabeled and labeled examples to learn better functions than possible in supervised setting alone | Self-training | Consistency regularization | Use of unlabeled cardiac magnetic resonance images alongside small dataset of labeled examples to detect hypertrophic cardiomyopathy |
| Reinforcement learning | Methods to teach an “agent” that iteratively interacts with its environment how to optimize a numerical reward | Optimal control | Deep reinforcement learning (e.g., AlphaGo Zero) | Selecting fluids and vasopressor dosing iteratively to manage sepsis for patients in the intensive care unit |
<!-- /float -->

<!-- float -->
[p. 3972]

![picture of TABLE 501-2](../../images/20-emerging-topics-in-clinical-medicine/ch501_p4015_table501-2.png)

**TABLE 501-2 Select Tools in the Modern Medical Machine Learning Toolkit**

| METHOD | DEFINITION | NOTES |
|---|---|---|
| Linear and logistic regression | Models a linear relationship between predictors and either a continuous or binary outcome variable; “traditional” statistical modeling | Necessary baseline. In small carefully curated clinical datasets, these methods often perform on par with more sophisticated methods |
| Gradient-boosted trees | Ensemble of “decision trees” with parameters optimized to efficiently learn accurate nonlinear functions in supervised setting | Efficient to train and often performs well on machine learning tasks with tabular data |
| Convolutional neural network (CNN) | Specialized deep learning architecture with groups of neurons (“convolutional filters”) that exploit structure | Widely-used deep learning model for medical imaging tasks (e.g., U-Net architecture for biomedical image segmentation) |
| Transformer models | Deep learning architecture designed for mapping input sequences to output sequences (e.g., text, speech) | Generative Pre-trained Transformer (GPT-4) and ChatGPT; state of of the art for tasks in natural language processing and machine translation |
| Latent diffusion models | A generative deep learning model that can create realistic synthetic data across multiple modalities | Can generate realistic, even award-winning art; popular tools include DALL-E2 and Stable Diffusion |
| Transfer learning | Family of approaches to adapt models trained for one task and apply to another task (across domains) | Useful for “jump-starting” a model for a new problem, e.g., many medical computer-vision models start with a network trained for a separate (often nonmedical) task such as ImageNet and may “fine-tune” for a particular medical application |
<!-- /float -->

[p. 3972] The values of the adjustable weights between neurons are learned during the training process. Neurons may be arranged into hierarchical layers that build an increasingly rich representation of input data. For example, convolutional neural networks are specialized architectures that combine groups of neurons with the mathematical operation of convolution (“convolutional filters”)—to exploit spatial structure (Table 501-2). Initial layers learn low-level features (e.g., edges) and then build to higher layers that learn motifs and objects, creating a powerful representation for discriminating between inputs using output labels (Fig. 501-3).

Modern neural networks may have many millions and even hundreds of billions of weight parameters. For example, the VGG-16 network by Simonyan and Zisserman, a path-breaking architecture and one of the top models in the ImageNet Large Scale Visual Recognition Challenge in 2014, had about 140 million parameters. These models would be considered small by contemporary standards; the GPT-3 model created by the company OpenAI has 175 billion parameters. The U-Net architecture by Ronneberger and colleagues, a convolutional neural network, is used frequently for biomedical image segmentation and other medical imaging tasks. Other deep learning models have architectures tailored for distinct tasks and data types including sequence to sequence and “transformer” models (the “T” in GPT-3/GPT-4), designed for sequential data, including unstructured text notes from electronic health records or patient queries (Table 501-2). In many deep learning applications, it is important to note that practitioners often do not train networks as a tabula rasa but instead benefit substantively from transfer learning (Table 501-2), where the weights may be initialized or “pretrained” from another task.

<!-- float -->
[p. 3972]

![FIGURE 501-2](../../images/20-emerging-topics-in-clinical-medicine/ch501_p4015_fig501-2.png)

FIGURE 501-2 The artificial neuron, the building block of deep learning models. Neuron k accepts weighted input from neurons in the preceding layer and applies a function [e.g., ReLU(x) = max(0,x), the rectified linear function] to the weighted sum of inputs (often with a bias term, not shown). During training, the weights are iteratively refined to improve data fitting.

Description (added): none written. Open the picture to see the figure.
<!-- /float -->

### PRACTICAL CONCEPTS IN TRAINING A MODERN MACHINE LEARNING MODEL

In this section, we provide a brief overview of practical concepts that emerge when training a modern machine learning model to help readers understand the constraints and choices that confront machine learning practitioners.

Often the first task is to define what a “good” prediction is by specifying a “loss function,” which quantifies the error between a model’s prediction and the true label (Table 501-3). There are many choices for this function. Linear regression uses quadratic loss; other examples include the cross-entropy and 0-1 loss. Given a loss function, the stochastic gradient descent method coupled with the backpropagation algorithm quantifies how to alter the adjustable weights in the network to optimize the loss function iteratively as labeled examples are provided to the network, either one by one or in batches. The weights themselves are often initialized carefully and frequently transferred over from another task. Most machine learning practitioners use specialized hardware called graphics processing units (GPUs) to perform these calculations. As with most computer hardware, GPUs range dramatically in performance and cost. Software frameworks like PyTorch and TensorFlow automate much of the otherwise cumbersome training process, abstracting away in a dozen lines what might have previously taken a team of machine learning engineers months to build. The machine learning community places great emphasis on generalization through near universal practices like widely available benchmark datasets and splitting training and testing data, with performance measures such as the area under the receiver operating curve (AUC) computed in held-out test data to improve estimates (Table 501-3).
