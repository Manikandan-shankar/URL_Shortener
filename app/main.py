from fastapi import FastAPI, Form
from fastapi.responses import FileResponse, RedirectResponse
from pathlib import Path
from app.database import get_connection
from app.hashservice import generate_short_code

app = FastAPI()

con = get_connection()
cur = con.cursor(buffered=True)


# Home page
@app.get("/")
def home():
    return FileResponse(
        Path(__file__).parent / "static" / "index.html"
    )


# Generate short URL
@app.post("/shorten")
def shorten(long_url: str = Form(...)):

    short_code = generate_short_code(long_url)

    cur.execute(
        "INSERT INTO urls (original_url, short_url) VALUES (%s, %s)",
        (long_url, short_code)
    )

    con.commit()

    return {
        "long_url": long_url,
        "short_url": f"http://127.0.0.1:8000/{short_code}"
    }


# Redirect and count clicks
@app.get("/{short_code}")
def redirect(short_code: str):

    cur.execute(
        "SELECT original_url FROM urls WHERE short_url = %s",
        (short_code,)
    )

    result = cur.fetchone()

    if result:

        cur.execute(
            "UPDATE urls SET click_count = click_count + 1 WHERE short_url = %s",
            (short_code,)
        )

        con.commit()

        return RedirectResponse(
            url=result[0],
            status_code=302
        )

    return {"error": "URL not found"}