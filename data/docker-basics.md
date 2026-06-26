# Docker Basics

Docker is a platform for building, shipping, and running applications inside containers. A container packages an application together with its dependencies so it runs the same way across different environments.

## Images and Containers
A Docker image is a read-only template that contains the application code, runtime, libraries, and configuration. A container is a running instance of an image. Many containers can be started from the same image.

## Dockerfile
A Dockerfile is a text file with instructions for building an image. Common instructions include FROM to choose a base image, COPY to add files, RUN to execute build commands, and CMD to set the default command that runs when the container starts.

## Layers and Caching
Each instruction in a Dockerfile creates a layer. Docker caches layers, so unchanged steps are reused on rebuild. Ordering instructions so that rarely changing steps come first, such as installing dependencies before copying source code, makes builds faster.

## Volumes
By default, data written inside a container is lost when the container is removed. Volumes let containers persist data outside their own filesystem, so the data survives container restarts and can be shared between containers.
