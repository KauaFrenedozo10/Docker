# Imagem base oficial do Python.
FROM python:3.13-slim

# Diretório de trabalho dentro da imagem.
WORKDIR /app

# Copia primeiro o arquivo de dependências.
COPY requirements.txt .

# Instala as dependências durante o build.
RUN python -m pip install --no-cache-dir -r requirements.txt

# Copia o restante da aplicação.
COPY . .

# Documenta a porta utilizada pela aplicação.
EXPOSE 5000

# Comando padrão executado ao iniciar o container.
CMD ["python", "app.py"]