---
title: 'Computer Vision and Robotics'
date: 2026-03-27
description: "Vision as an ill-posed inverse problem, SLAM, Kalman and particle filters, motion planning and PID control show how hard intelligence is in the physical world."
permalink: /nature/289-computer-vision-and-robotics/
chapter: 15
chapter_title: 'Intelligence and Artificial Intelligence'
order: 289
tags:
   - machine-learning
   - autonomy
   - perception
   - control
   - artificial-intelligence
---

A language model manipulates words. A robot has to survive contact with the world. It must work out where objects are, what they are, how they are moving and which action is safe, and it must do this quickly enough to act. Computer vision and robotics are the parts of artificial intelligence that meet physical reality, and that meeting makes almost every problem harder.

## Seeing Is Inference

**Computer vision** tries to extract useful structure from images and video. A camera delivers only an array of pixel values. Nothing in that array is labelled "cat", "door" or "pedestrian"; the system has to infer such things. In this sense vision is an inverse problem. The world produces an image through geometry, lighting, materials and the position of the camera, and vision tries to run that process backwards, from the image to its causes.

The difficulty is that the problem is ill-posed. Many different worlds can produce nearly the same image: a small object nearby and a large object far away, a dark surface in bright light and a pale surface in shadow. One image is compatible with many shapes, depths and illuminations. A vision system can only choose among them by using prior assumptions about how the world usually is, which is also what human vision does.

Classical systems started from low-level cues. Edges, the places where brightness changes sharply, often mark object boundaries, but they can also come from texture or shadows, so not every edge is a real boundary. Researchers designed local features such as corners, SIFT descriptors and HOG histograms to describe small patches in a way that survived changes in scale and lighting. The turning point came in 2012, when the convolutional network AlexNet won the ImageNet competition by a wide margin. From then on, networks learned hierarchical features directly from data instead of using handcrafted ones. Around 2020, Vision Transformers showed that an image could also be cut into patches and processed with attention, with less built-in bias towards local structure than convolution. Different architectures turned out to be able to learn the same tasks.

Those tasks form a ladder of difficulty. Classification asks what category an image belongs to: a dog, an airplane, a type of tumour. Detection asks which objects are present and where, and returns a class and a bounding box for each. Segmentation labels individual pixels; semantic segmentation gives each pixel a category, while instance segmentation also separates two cups on the same table. Robots also need distance. Depth can come from lidar, from monocular cues such as perspective, or from stereo vision, where two cameras a short distance apart see the same point at slightly different positions and the size of that disparity reveals how far away it is, much as our two eyes do. Video adds time: optical flow estimates apparent motion between frames, and tracking keeps the identity of an object from one frame to the next, which links perception to memory.

A scene, finally, is more than a list of objects. A kitchen contains relations such as a cup on the table or a person near the sink, and context shapes interpretation: an object with a long handle and a metal head is probably a hammer if it lies in a toolbox. Modern multimodal models connect images with text and audio, so a picture can be described in words and a text prompt can guide image analysis. This also helps ground language, since words like "red" and "cup" become linked to visual patterns rather than only to other words.

Learned vision has known weak points. Tiny, carefully chosen changes to an image can make a classifier fail completely, which shows that networks may rely on features very different from the ones humans use. A system trained on sunny streets may fail in snow, fog or an unfamiliar city. If training data underrepresent certain environments or groups of people, performance becomes uneven, with practical and ethical consequences.

## Knowing Where You Are

**Robotics** combines perception, planning, control and actuation, and its mistakes have physical consequences. The classical architecture follows a cycle: sense, build a world model, plan, act. It works well in structured settings such as factories, but it can be too slow when the world changes quickly. Reactive systems link perception more directly to action, with rules such as "if there is an obstacle on the left, turn right", which cuts planning time and improves responsiveness.

From the mid-1980s Rodney Brooks at MIT pushed this idea further with his **subsumption architecture**. Simple behaviour layers, such as avoiding obstacles or wandering, run in parallel, and higher layers can suppress or coordinate lower ones. Brooks argued that intelligence does not need a detailed internal model of the world, summed up in his phrase that "the world is its own best model". His robots challenged the heavy symbolic planning of earlier AI, although the strongest form of his claim is still debated.

A mobile robot must also answer the question "Where am I?" Localization estimates its pose, meaning its position and orientation, from noisy sensors. Often the robot also needs a map of walls, obstacles and landmarks, and the two problems depend on each other: a good map helps localization, and good localization helps build the map. **Simultaneous Localization and Mapping**, or SLAM, estimates the robot's trajectory and the map together and is one of the central problems of the field.

Because sensors are imperfect, robots usually keep probabilistic beliefs about their state rather than single answers, and Bayesian estimation becomes everyday engineering. The **Kalman filter**, published by Rudolf Kálmán in 1960, estimates a hidden state for systems with linear dynamics and Gaussian noise by fusing predictions with noisy measurements; extended and unscented variants handle nonlinear systems. Particle filters take a different route and represent uncertainty with many sampled hypotheses, each a guess about where the robot might be. They suit nonlinear, non-Gaussian problems, and robot localization is one of their most common uses.

## Planning and Moving

Once a robot knows where it is, it needs a collision-free path. For a robot arm, each full set of joint angles is a single point in a **configuration space**, which may have six or more dimensions, and motion planning becomes the search for a path through that space that avoids the regions where the arm would hit something. Exhaustive search is hopeless in so many dimensions. Sampling-based planners, such as the Probabilistic Roadmap (PRM, mid-1990s) and Rapidly-exploring Random Trees (RRT, introduced by Steven LaValle in 1998), sample the space at random and connect the samples, which makes high-dimensional planning tractable.

A plan says where to go; **control** decides how to get there, using feedback to correct errors along the way. The classic PID controller combines three terms: a proportional term that reacts to the current error, an integral term that removes long-standing offsets, and a derivative term that damps sudden changes. It is simple, and a large share of industrial systems still rely on it. Model Predictive Control is more elaborate. It repeatedly predicts the system's future behaviour, optimizes a sequence of actions, executes only the first one and then plans again, a form of receding-horizon reasoning.

Manipulation is harder still. To grasp an object, a robot must decide where to make contact, how much force to use and whether the object will slip, so vision and control have to cooperate. Touch supplies information that cameras cannot, such as pressure, texture and the first signs of slipping, and robust manipulation often needs both. Human hands remain far more dexterous than any robot hand.

Robots also show why the body matters. A good controller can exploit body geometry and passive dynamics, so not all intelligence lives in software. Soft robots made of compliant materials take this furthest: their bodies adapt to contact on their own, and the mechanical structure performs part of the control, an example of morphological computation.

## Learning, Safety and the Closed Loop

Many robot behaviours are now learned rather than programmed. Training in simulation is cheap and safe, but policies often break on real hardware because friction, lighting and dynamics differ. One remedy is domain randomization: vary the simulation widely during training so that the real world looks like just another variation. Imitation learning lets robots learn from human demonstrations, which avoids much difficult exploration, though demonstrations can be imperfect and the robot must still generalize. Reinforcement learning can produce locomotion and manipulation skills, but physical trials are slow, expensive and risky, so sample efficiency matters greatly.

Safety changes the nature of errors. A robot can crash, injure people or damage property, so its failures cannot be treated like wrong answers on a benchmark. Robots that work near people also need motion that is legible and predictable, and the physically optimal movement is not always the socially acceptable one. Autonomous vehicles show the whole loop under uncertainty: perception, prediction, planning and control, with the added challenge that pedestrians, cyclists and other drivers have intentions of their own. Physical prediction becomes social prediction.

For the same reason, vision accuracy alone is a poor measure. A small perception error matters only if it changes what the robot does, so evaluation has to consider the entire closed loop. This leads to a broader point. A robot does not need a perfect reconstruction of reality, only enough information for the action at hand. It can describe objects by what it can do with them, as graspable, pushable or traversable, which brings James Gibson's idea of affordances into engineering. It can also move to see better: change its viewpoint, approach an object or turn on a light. Sensing then becomes an action in its own right.

Vision and robotics thus show that intelligence becomes much harder once symbols have to connect to physical reality. An embodied agent must combine perception, uncertainty, planning and control in a world that offers no clean labels and pushes back against every mistake. Intelligence here is not the passive reception of data but the active control of what information to gather, and when.
