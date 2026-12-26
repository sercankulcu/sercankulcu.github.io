---
title: 'Machine Learning Is Becoming A Normal Software Tool'
excerpt: "When machine learning beats hand-written rules, and the traps developers must check: weak baselines, data leakage, distribution shift and overfitting."
date: 2018-10-21
permalink: /posts/2018/10/machine-learning-is-becoming-a-normal-software-tool/
tags:
  - artificial-intelligence
  - software
---

A company has 1,000 customers, and in a normal month 50 of them leave. A developer trains a model to predict who will be next, and it is right in 95 percent of the cases. Here is another model with the same result, and it fits on one line: "nobody will leave". It is right about the 950 who stay, wrong about the 50 who go, and completely useless.

I begin with this example because the first model has become so easy to build. Machine learning is no longer something I hear about only in research papers. scikit-learn has offered the classical algorithms in Python since 2010. TensorFlow has been open source since November 2015, and Keras, which Google adopted as its high-level interface in 2017, makes it friendlier. Many researchers prefer PyTorch, released by Facebook in January 2017, because its programs are easier to debug. If you have no machine for the training, Amazon, Google and Microsoft will rent you one. With these tools, a good programmer can have a churn model running by the evening. Knowing whether it is any good takes longer.

## A better model with a worse number

Suppose the developer tries again, and the new model warns about 70 customers. Of these, 30 really leave and 40 would have stayed anyway. It misses the other 20. Count the correct answers: 30 who left and 910 who stayed make 940 out of 1,000, or 94 percent.

By accuracy it has lost against the model that does nothing. But the company now has a list of 70 names, and nearly every second person on it is about to go. It can telephone them. So the first thing to do with an accuracy figure is to ask what a lazy guess would have scored, and the second is to ask which mistakes are expensive. Here an unnecessary phone call costs little, and a lost customer costs more.

## When the number is too good

Then one morning the accuracy is 99.8 percent. This is the moment to be suspicious.

Perhaps one of the columns in the data is the date on which a customer closed the account. The model has discovered that people who have cancelled tend to leave. This is called data leakage: the answer has slipped into the question. Such a column is empty for the customers you want to know about, so the model will fail on its first working day.

Or perhaps the model has learned the customers by heart, which is called overfitting. We hold back a part of the data for testing in order to catch this, but it works only if the test data has really been left alone. If you have looked at it while choosing the columns, or tried forty versions and kept the one with the best test score, the exam questions were known in advance.

Even an honest model gets old. It has learned from last year's customers, and since then the prices have changed and a competitor has opened. No error message appears when this happens. The predictions slowly become worse, and somebody has to measure them regularly and decide when to train again.

## Do you need it at all?

For many jobs, the best model is an `if` statement. The rules for tax, for a valid date or for sorting a list are known exactly. Written as code they are quick to test, and when something is wrong you can find the line. If you can write the rule by hand and it works, write it by hand.

Machine learning is for the cases where we have examples but cannot state the rule. Nobody can define spam exactly, and the spammers change it every week, but we have mountains of messages that somebody has marked. Recognizing pictures and speech is similar, and so is noticing that a log file looks strange.

In language this area is growing quickly. In June OpenAI published its GPT model, which is first trained on a large amount of plain text and then adapted to a particular task with far fewer labelled examples. On October 11, ten days ago, Google followed with BERT, which improved the best known results on eleven language tasks at once. I expect this pattern, a large general training and then a small special one, to become the usual way of working with text. Then even the evening of training will become shorter, and the checking will not.

## Somebody has to answer

A prediction also does not explain itself. Suppose a bank's model finds that the postcode is a good predictor of unpaid loans. It may be quite accurate on old data, and it may also have found a polite way to refuse everybody from a poor district. The customer who asks why deserves a better answer than "the model said so".

This is why I do not think that every developer must be able to build a neural network from nothing. It is more useful to be the person in the meeting who hears "95 percent" and asks how many customers leave in a normal month.
