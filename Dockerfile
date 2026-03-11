FROM python:3.12-slim-bullseye

WORKDIR /app

COPY requirements.txt ./

RUN pip install --no-cache-dir -r requirements.txt

RUN useradd -m myuser && mkdir logs qr_codes && chown -R myuser:myuser /app

COPY --chown=myuser:myuser . .

USER myuser

ENTRYPOINT ["python", "main.py"]

CMD ["--url", "https://github.com/sm3676"]