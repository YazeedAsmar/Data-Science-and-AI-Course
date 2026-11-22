# Stage 4 — Deep Learning & Neural Networks

[![Open Deep Learning Learning Map](https://img.shields.io/badge/Open-Miro%20Learning%20Map-FFD02F?logo=miro&logoColor=050038)](https://miro.com/app/board/uXjVENZFMbQ=/)

> **Primary visual reference:** [Deep Learning — Miro Board](https://miro.com/app/board/uXjVENZFMbQ=/)

---

## Program Overview

| Item | Details |
|---|---|
| Program | Data Science & AI Complete Curriculum |
| Stage | 4 — Deep Learning & Neural Networks |
| Suggested duration | 20 hours |
| Level | Intermediate |
| Target audience | Graduates in Computer Science, IT, or related fields |
| Main outcome | Understand and implement core deep learning architectures |
| Main tools | TensorFlow, Keras, PyTorch, OpenCV |

This stage moves from traditional machine learning to neural-network-based approaches. Learners study the foundations of neural networks, understand how models learn, and explore architectures for image, sequence, and generative tasks.

The **Miro board linked above is the primary visual learning map** for this stage. Use it alongside the topics, projects, and learning activities in this README.

## Learning Outcomes

By the end of this stage, learners should be able to:

- Explain the basic structure of an artificial neural network.
- Describe the role of perceptrons, activation functions, and loss functions.
- Explain how backpropagation and gradient descent update model parameters.
- Recognize when CNNs, RNNs, LSTMs, and GRUs are suitable for a problem.
- Understand the purpose of transfer learning and pretrained models.
- Describe the main ideas behind autoencoders and GANs.
- Build and evaluate introductory deep learning models using an appropriate framework.
- Select a suitable project approach for image, sequence, or generative tasks.

## Curriculum Scope

The following topics are taken from **Stage 4: Deep Learning & Neural Networks** in the supplied *Data Science & AI Complete Curriculum Roadmap* (pages 3–4 of the PDF).

### 1. Neural Network Foundations

- Neural network basics
- Perceptron
- Activation functions
- Loss functions

**Learning focus:** Understand how a neural network receives inputs, calculates outputs, and represents a learning problem.

### 2. How Neural Networks Learn

- Backpropagation
- Gradient descent

**Learning focus:** Understand how prediction errors are used to calculate gradients and update model parameters during training.

### 3. Convolutional Neural Networks (CNNs)

- CNN fundamentals
- Image-focused neural network architectures

**Learning focus:** Understand why convolutional architectures are useful for image-related tasks and how they support image classification projects.

### 4. Recurrent Neural Networks (RNNs)

- Recurrent Neural Networks
- Long Short-Term Memory (LSTM)
- Gated Recurrent Units (GRU)

**Learning focus:** Understand neural network approaches designed for sequential data and their use in tasks such as sentiment analysis.

### 5. Transfer Learning

- Transfer learning concepts
- Reusing knowledge from pretrained models

**Learning focus:** Understand how a model trained on one dataset or task can provide a useful starting point for another task.

### 6. Generative Models

- Autoencoders
- Generative Adversarial Networks (GANs)

**Learning focus:** Understand introductory generative learning approaches and how they can be used to create or reconstruct data.

## Suggested Learning Sequence

The roadmap lists the topics but does not assign individual hours to each one. The following is a **suggested teaching sequence**, designed to fit the 20-hour stage duration.

| Block | Suggested focus | Suggested time |
|---|---|---:|
| 1 | Neural network foundations: perceptron, activations, and loss | 3 hours |
| 2 | Backpropagation and gradient descent | 3 hours |
| 3 | CNNs and image classification | 4 hours |
| 4 | RNNs, LSTMs, and GRUs | 3 hours |
| 5 | Transfer learning | 2 hours |
| 6 | Autoencoders, GANs, and project work | 5 hours |
| **Total** |  | **20 hours** |

*These block durations are a proposed instructional plan, not a breakdown specified in the source curriculum.*

## Tools & Technologies

The source curriculum identifies the following tools:

| Tool | Role in this stage |
|---|---|
| **TensorFlow** | Deep learning framework |
| **Keras** | High-level API for building and training neural networks |
| **PyTorch** | Deep learning framework for model development |
| **OpenCV** | Image processing and computer vision support |

The framework used in each practical notebook or project should be stated clearly so learners can prepare the correct environment.

## Practical Projects

The curriculum proposes the following project directions (source roadmap, page 4):

### Project 1 — Image Classification

**Suggested datasets:** CIFAR-10 or MNIST

Build a model that assigns an image to one of a set of predefined classes.

Possible workflow:
1. Load and inspect the image dataset.
2. Prepare image arrays and labels.
3. Build a CNN model.
4. Train the model and monitor its performance.
5. Evaluate predictions on unseen images.
6. Review misclassified examples.

### Project 2 — Object Detection or Face Recognition

Explore a computer vision task that identifies objects or faces in images.

The exact dataset, model architecture, and implementation scope should be selected by the instructor according to the available time and computing resources.

### Project 3 — Sentiment Analysis with RNN

Build a sequence model that classifies text according to sentiment.

Possible workflow:
1. Prepare and tokenize text.
2. Convert tokens into numerical sequences.
3. Build an introductory RNN-based model.
4. Explore LSTM or GRU as sequence-model alternatives.
5. Evaluate classification performance and inspect errors.

### Project 4 — Image Generation with GANs

Explore how Generative Adversarial Networks can learn to generate new samples.

The project can begin with a small, accessible dataset and a simplified GAN implementation.

## Recommended Practical Workflow

For each practical exercise, follow a consistent model-development process:

1. **Define the task:** identify the input, expected output, and evaluation goal.
2. **Inspect the data:** understand its format, size, labels, and limitations.
3. **Prepare the data:** apply the transformations required by the task.
4. **Build the model:** select an architecture that matches the data and objective.
5. **Train:** monitor training behavior and relevant metrics.
6. **Evaluate:** assess performance on data not used for training.
7. **Interpret:** inspect errors, limitations, and possible improvements.
8. **Communicate:** summarize the model, results, and next steps.

## Prerequisites

Learners should have completed the earlier stages of the program or have equivalent knowledge of:

- Python programming.
- NumPy and basic data manipulation.
- Basic statistics and linear algebra.
- Supervised machine learning concepts.
- Training and evaluating models.
- Classification metrics and overfitting.

A working understanding of train/validation/test splits is important when evaluating neural networks.

## Learning Resources

- **Primary visual learning map:** [Open the Deep Learning Miro Board](https://miro.com/app/board/uXjVENZFMbQ=/)
- **Program curriculum:** Data Science & AI Complete Curriculum Roadmap — Stage 4, pages 3–4.
- **Program duration reference:** Suggested Learning Path Summary — page 8.

## Completion Checklist

- [ ] Explain the perceptron and the basic structure of a neural network.
- [ ] Describe the purpose of activation and loss functions.
- [ ] Explain backpropagation and gradient descent at a conceptual level.
- [ ] Identify suitable use cases for CNNs.
- [ ] Explain the role of RNNs, LSTMs, and GRUs in sequence learning.
- [ ] Explain the purpose of transfer learning.
- [ ] Describe the basic ideas behind autoencoders and GANs.
- [ ] Complete at least one practical deep learning project.
- [ ] Evaluate a model using data that was not used for training.

## Expected Outcome

After completing this stage, learners should have a practical introduction to neural networks and the ability to recognize and implement foundational deep learning approaches for image, sequential, and generative tasks.

This stage provides the foundation for the next curriculum areas:

- **Stage 5:** Natural Language Processing (NLP)
- **Stage 6:** Retrieval-Augmented Generation (RAG) & Advanced LLMs

---

## Source Alignment

This README is based on the supplied *Data Science & AI Complete Curriculum Roadmap*:

- **Pages 3–4:** Stage 4 topics, tools, and suggested projects.
- **Page 8:** Deep Learning duration of 20 hours and the stated outcome, “Neural Networks & Vision Models.”

The Miro board is included as the primary visual learning reference. Its board contents could not be independently extracted in this session, so no specific diagram labels or additional board-only topics have been attributed to it.

**Next stage:** Natural Language Processing (NLP).
