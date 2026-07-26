# 📍 Camera 3D + 360 Viewer

Stream 2 PoC: Visualizador 3D com Cesium.js + Point Clouds (LiDAR) + Viewer 360 (Insta360)

## Stack

- **Backend:** Flask 3.0 + Python 3.11+
- **Frontend:** Cesium.js (3D mapping) + Three.js (360 viewer)
- **Storage:** Cloudflare R2 (S3-compatible)
- **Data:** Point Cloud (PLY format) + Video (MP4)

## Quick Start (Local)

### 1. Clone & Setup

```bash
cd camera-3d-360
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Run Server

```bash
python app.py
```

Server está em **http://localhost:5000**

### 3. Test

Abre browser: http://localhost:5000

Deves ver:
- Mapa Cesium com Lisboa
- 1 ponto vermelho (dummy LiDAR capture)
- Viewer 360 (mock video)

## Project Structure

```
camera-3d-360/
├── app.py                 # Flask server
├── requirements.txt       # Dependencies
├── README.md             # Este ficheiro
├── .gitignore            # Git exclusões
│
├── templates/
│   └── index.html        # Cesium + Three.js UI
│
├── static/
│   └── assets/           # Mock data (PLY, MP4)
│
├── data/
│   └── dummy.ply         # Dummy point cloud
│
└── config/
    └── .env.example      # Template env vars
```

## Features (Roadmap)

### v1.0 (PoC - 16 ago)
- [x] Cesium viewer com mapa base
- [x] Upload/display point clouds (PLY)
- [x] Mock LiDAR captures (geoloc)
- [x] Three.js 360 viewer (mock video)
- [ ] Integração R2 (opcional para PoC)

### v1.1 (Production - Setembro)
- [ ] Real LiDAR pipeline (iPhone 12 Pro)
- [ ] GPS georeferenciação automática
- [ ] Insta360 video real
- [ ] Deploy Railway
- [ ] Analytics dashboard

## Environment Variables

Cria `.env` (copiar `.env.example`):

```env
FLASK_ENV=development
FLASK_DEBUG=True
R2_ENDPOINT=https://YOUR_ACCOUNT.r2.cloudflarepages.com
R2_ACCESS_KEY=your_access_key
R2_SECRET_KEY=your_secret_key
R2_BUCKET=multimedia-lidar
```

## API Endpoints

| Endpoint | Método | Descrição |
|----------|--------|-----------|
| `/` | GET | Página principal (Cesium viewer) |
| `/api/captures` | GET | Lista de captures LiDAR (JSON) |
| `/api/360-videos` | GET | Lista de videos 360 (JSON) |

## Testing

```bash
# Dummy capture (Lisboa)
curl http://localhost:5000/api/captures

# Resposta esperada:
[
  {
    "id": "dummy_001",
    "name": "Dummy LiDAR Capture",
    "location": "Lisboa, Parque da Cidade",
    "coordinates": {"lat": 38.7223, "lon": -9.1393, "alt": 78.5},
    "ply_url": "/data/dummy.ply"
  }
]
```

## Development Tips

### Add New Capture (Local)

1. Coloca ficheiro `.ply` em `data/`
2. Adiciona entrada em `app.py` (route `/api/captures`)
3. Restart server

### Debug Cesium

Abre browser DevTools → Console para ver logs de carregamento PLY

### 360 Video (Three.js)

Mock video está em `static/assets/mock360.mp4`
- Muda via `templates/index.html` → `THREE_VIDEO_URL`

## Deployment (Setembro)

```bash
# Push para Railway
railway link
railway deploy

# Domínio custom
railway domain
```

## Contributors

- Pedro Alves Martins (@pedromartins)

## License

MIT

---

**Status:** PoC em desenvolvimento (Fase 2.1)  
**Deadline:** 16 agosto 2026  
**Contact:** [Your email]
