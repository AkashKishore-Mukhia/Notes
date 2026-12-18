# Dockerfile

```dockerfile
# start by basing this image on another image
FROM node

# Metadata about the docker image
LABEL mata_data=""

# The ARG instruction defines a variable that user can pass at build time.
ARG user="read_only"

# set the path as current working dir / sets the working directory for the image.
WORKDIR /app     # pwd=/app 

# ENV variables used inside the container (this variable will be ingested into the docker image metadata for each change
# we need to rebuild the image. It's advised to use env inside docker compose file where changes can be used with rebuilding
# the image)
ENV MONGO_DB_USERNAME=admin \
    MONGO_DB_PWD=password

# Execute any linux command you want inside container
RUN mkdir -p /home/app

# copy file from host machine to container environment
COPY . /home/app

# Entry point command (command that required you to run while container startup)
CMD ['node', 'server.js']

```
> Note: should be always save as `Dockerfile`





