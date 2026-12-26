---
title: 'Serverless Computing And The Idea Of Less Maintenance'
excerpt: "Serverless computing in 2017: what AWS Lambda removes, an image-resize example, and the costs that follow: cold starts, debugging, pricing and lock-in."
date: 2017-03-26
permalink: /posts/2017/03/serverless-computing-and-less-maintenance/
tags:
  - cloud
  - software
---

Your website lets people upload photographs, and every photograph needs a smaller copy. The work takes two seconds, perhaps thirty times a day. For this minute of work you can rent a server, which then has to be patched, monitored and restarted for the other 1,439 minutes.

This is the kind of job for which "serverless" computing was invented. The word is a little funny, because the servers have not disappeared. They are in Amazon's data centres in Virginia or Oregon, and somebody else looks after them. AWS Lambda started in November 2014, Azure Functions followed in 2016, and Google Cloud Functions is in beta. You write a function, say which event should start it, and hand it over.

## The whole program

```python
import boto3
from PIL import Image
import io

def handler(event, context):
    s3 = boto3.client('s3')
    bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']
    
    obj = s3.get_object(Bucket=bucket, Key=key)
    image = Image.open(io.BytesIO(obj['Body'].read())).convert('RGB')
    image.thumbnail((800, 800))
    
    buffer = io.BytesIO()
    image.save(buffer, format='JPEG')
    s3.put_object(Bucket='resized-bucket', Key=key, Body=buffer.getvalue())
```

When a file arrives in the S3 bucket, Lambda calls `handler`, which fetches the picture, shrinks it and stores the result in a second bucket. (The second bucket is important. If the small copy went into the first one, it would be a new upload, and the function would start itself again.) Nothing runs between two uploads, and if a thousand pictures arrive together, the platform starts more copies of the function.

The price follows the same logic. You pay about 1.7 cents for 1,000 gigabyte-seconds, measured in steps of 100 milliseconds, and 20 cents for a million calls. If the function has half a gigabyte of memory and needs two seconds, a thousand pictures a month cost less than two cents, and the free allowance covers even that.

## A file called "my photo.jpg"

One day a user complains that her picture has no small copy. There is no machine to log in to. There is an entry in CloudWatch, Amazon's logging service, which says that the file could not be read, although you can see it in the bucket.

The reason is that S3 encodes file names in its events as if they were web addresses. "my photo.jpg" arrives as "my+photo.jpg", and no file has that name. The cure is one call to `unquote_plus` before the key is used. Finding it is harder, because the function on your laptop, tested with a neat name that you typed yourself, works perfectly. To repeat the failure you need the real event, the same runtime and the same permissions, and the tools for doing this locally are still young. The platform has taken away the maintenance, and part of the view has gone with it.

There are two more surprises. If the function has not been used for a while, the platform must prepare a new container first, and this "cold start" adds between 100 milliseconds and a second. Nobody notices this for a thumbnail, but in front of a login button it is annoying. And the pricing that is so kind to small projects has no upper end. A million pictures a month cost about 17 dollars, and a hundred million about 1,700. Somewhere on the way an ordinary server becomes cheaper, and a busy event stream can take you past that point without asking, unless you have set a budget alert.

## How much do you want to hand over?

From hardware to virtual machines, then to containers and now to functions, each step has taken some work from us and some control as well. Moving back is not free either. Our function is short, but it knows S3 events, S3 storage and CloudWatch, and a larger one would also know API Gateway and DynamoDB. Taking it to Azure or Google means writing a good part of it again.

So it depends on whether you would have used the control. Someone who receives payment messages from Stripe has no wish to configure a Linux kernel. A trading system that counts microseconds should stay far away from cold starts. Most applications are somewhere in between, and there it is mostly a question of what your team is good at looking after. For thirty photographs a day, I would let Amazon have the other 1,439 minutes.

**Sources:** [AWS Lambda pricing (AWS)](https://aws.amazon.com/lambda/pricing/), [Understanding and controlling AWS Lambda costs (Serverless)](https://serverless.com/blog/understanding-and-controlling-aws-lambda-costs/), [Event message structure (Amazon S3 documentation)](https://docs.aws.amazon.com/AmazonS3/latest/dev/notification-content-structure.html)
