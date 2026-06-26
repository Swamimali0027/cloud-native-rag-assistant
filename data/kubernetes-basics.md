# Kubernetes Basics

Kubernetes is an open-source platform for automating the deployment, scaling, and management of containerised applications. It groups containers into logical units to make management and discovery easier.

## Pods
A pod is the smallest deployable unit in Kubernetes. A pod wraps one or more containers that share the same network namespace and storage. Containers in the same pod can reach each other over localhost. Pods are considered disposable: when a pod fails, Kubernetes replaces it rather than repairing it.

## Deployments
A Deployment describes the desired state for a set of identical pods, such as how many replicas should run and which container image to use. The Deployment controller continuously works to match the actual state to the desired state, recreating pods that crash and rolling out new versions gradually.

## Services
A Service provides a stable network endpoint for a set of pods. Because pods come and go, their IP addresses change. A Service gives clients a single, consistent address and load-balances traffic across the healthy pods behind it.

## Horizontal Pod Autoscaler
The Horizontal Pod Autoscaler (HPA) automatically changes the number of pod replicas based on observed metrics such as CPU utilisation. When load rises above a target threshold the HPA adds pods, and when load falls it removes them, helping an application handle variable traffic efficiently.
