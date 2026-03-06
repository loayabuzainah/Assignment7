# Step 1: Start from a lightweight Node.js base image
FROM node:14-alpine

# Step 2: Set working directory inside the container
WORKDIR /app

# Step 3: Copy package files first — enables layer caching
COPY package*.json ./

# Step 4: Install dependencies
RUN npm install

# Step 5: Copy the rest of the source code
COPY . .

# Step 6: Document the port the app listens on
EXPOSE 3000

# Step 7: Default command to run the app
CMD ["node", "index.js"]
