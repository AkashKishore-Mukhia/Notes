# Dockerfile

```python
# start by basing this image on another image
FROM node

# ENV variables used inside the container (this variable will be ingested into the docker image metadata for each change
# we need to rebuild the image. It's advised to use env inside docker compose file where changes can be used with rebuilding
# the image)
ENV MONGO_DB_USERNAME=admin \
    MONGO_DB_PWD=password

# Execute any linux command you want inside container
RUN mkdir -p /home/app



```
