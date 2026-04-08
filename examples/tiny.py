from nebula import Nebula
from nebula.middleware import Middleware
from nebula_cors import CORSMiddleware

app = Nebula(
    middlewares=[Middleware(CORSMiddleware, allow_methods=["GET"])] 
)

@app.route("/", ["GET", "POST"])
async def root():
    return "<h1>Welcome!</h1>"

if __name__ == "__main__":
    app.run()

