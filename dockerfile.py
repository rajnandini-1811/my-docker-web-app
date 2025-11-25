# Use Nginx image to serve static content
FROM nginx:alpine

# Copy website files into the Nginx default public directory
COPY . /usr/share/nginx/html