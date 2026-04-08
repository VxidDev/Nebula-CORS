# Nebula-CORS

An add-on for Nebula that provides CORS support

## Usage:

```python
from nebula import Nebula
from nebula.middleware import Middleware
from nebula_cors import CORSMiddleware

app = Nebula(
    middlewares=[Middleware(CORSMiddleware)] 
)

@app.route("/", ["GET", "POST"])
async def root():
    return "<h1>Welcome!</h1>"

if __name__ == "__main__":
    app.run()
```


