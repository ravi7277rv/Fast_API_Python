module.exports = {
  apps: [
    {
      name: "fastapi-app",
      script: "python",
      args: "-m uvicorn app:app --host 0.0.0.0 --port 6000",
      interpreter: "none",
      cwd: "./",
      instances: 1,
      autorestart: true,
      watch: false,
      max_memory_restart: "500M",
      env: {
        ENV: "production"
      }
    }
  ]
}