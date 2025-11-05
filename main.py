import crud
import models
import schemas

from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from database import SessionLocal, engine
from fastapi.middleware.cors import CORSMiddleware
# Buat tabel database
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="API ETA Karawang", version="1.0.0")

# CORS (boleh dihapus kalau tidak perlu)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "API FastAPI berjalan di Vercel"}

# Tambahkan ini untuk Vercel
handler = app

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/karyawans/", response_model=schemas.Karyawan, status_code=201)
def create_karyawan(karyawan: schemas.KaryawanCreate, db: Session = Depends(get_db)):
    db_karyawan = crud.get_karyawan_by_email(db, email=karyawan.email)
    if db_karyawan:
        raise HTTPException(status_code=400, detail="Email sudah terdaftar")
    return crud.create_karyawan(db=db, karyawan=karyawan)


@app.get("/karyawans/", response_model=list[schemas.Karyawan])
def read_karyawans(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    karyawans = crud.get_karyawans(db, skip=skip, limit=limit)
    return karyawans


@app.get("/karyawans/{karyawan_id}", response_model=schemas.Karyawan)
def read_karyawan(karyawan_id: int, db: Session = Depends(get_db)):
    db_karyawan = crud.get_karyawan(db, karyawan_id=karyawan_id)
    if db_karyawan is None:
        raise HTTPException(status_code=404, detail="Karyawan tidak ditemukan")
    return db_karyawan


@app.put("/karyawans/{karyawan_id}", response_model=schemas.Karyawan)
def update_karyawan(
    karyawan_id: int, karyawan: schemas.KaryawanCreate, db: Session = Depends(get_db)
):
    db_karyawan = crud.update_karyawan(
        db, karyawan_id=karyawan_id, karyawan_update=karyawan
    )
    if db_karyawan is None:
        raise HTTPException(status_code=404, detail="Karyawan tidak ditemukan")
    return db_karyawan


@app.delete("/karyawans/{karyawan_id}")
def delete_karyawan(karyawan_id: int, db: Session = Depends(get_db)):
    db_karyawan = crud.delete_karyawan(db, karyawan_id=karyawan_id)
    if db_karyawan is None:
        raise HTTPException(status_code=404, detail="Karyawan tidak ditemukan")
    return {"message": "Karyawan berhasil dihapus"}


#####################################################################################
#####################################################################################


@app.post(
    "/inventaris/",
    response_model=schemas.Inventaris,
    status_code=status.HTTP_201_CREATED,
)
def create_inventaris(
    inventaris: schemas.InventarisCreate, db: Session = Depends(get_db)
):
    try:
        return crud.create_inventaris(db=db, inventaris=inventaris)
    except IntegrityError:
        # Tangkap error jika nomor seri sudah ada
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Nomor seri sudah ada. Gunakan nomor seri yang berbeda.",
        )


@app.get("/inventaris/", response_model=list[schemas.Inventaris])
def read_inventariss(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    inventariss = crud.get_inventariss(db, skip=skip, limit=limit)
    return inventariss


@app.get("/inventaris/{inventaris_id}", response_model=schemas.Inventaris)
def read_inventaris(inventaris_id: int, db: Session = Depends(get_db)):
    db_inventaris = crud.get_inventaris(db, inventaris_id=inventaris_id)
    if db_inventaris is None:
        raise HTTPException(status_code=404, detail="Inventaris tidak ditemukan")
    return db_inventaris


@app.put("/inventaris/{inventaris_id}", response_model=schemas.Inventaris)
def update_inventaris(
    inventaris_id: int,
    inventaris: schemas.InventarisCreate,
    db: Session = Depends(get_db),
):
    db_inventaris = crud.update_inventaris(
        db, inventaris_id=inventaris_id, inventaris_update=inventaris
    )
    if db_inventaris is None:
        raise HTTPException(status_code=404, detail="Inventaris tidak ditemukan")
    return db_inventaris


@app.delete("/inventaris/{inventaris_id}")
def delete_inventaris(inventaris_id: int, db: Session = Depends(get_db)):
    crud.delete_inventaris(db, inventaris_id=inventaris_id)
    return {"message": "Inventaris berhasil dihapus"}


@app.post(
    "/dokter/", response_model=schemas.Dokter, status_code=status.HTTP_201_CREATED
)
def create_dokter(dokter: schemas.DokterCreate, db: Session = Depends(get_db)):
    return crud.create_dokter(db=db, dokter=dokter)


@app.get("/dokter/", response_model=list[schemas.Dokter])
def read_dokters(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    dokters = crud.get_dokters(db, skip=skip, limit=limit)
    return dokters


@app.get("/dokter/{dokter_id}", response_model=schemas.Dokter)
def read_dokter(dokter_id: int, db: Session = Depends(get_db)):
    db_dokter = crud.get_dokter(db, dokter_id=dokter_id)
    if db_dokter is None:
        raise HTTPException(status_code=404, detail="Dokter tidak ditemukan")
    return db_dokter


@app.delete("/dokter/{dokter_id}")
def delete_dokter(dokter_id: int, db: Session = Depends(get_db)):
    crud.delete_dokter(db, dokter_id=dokter_id)
    return {"message": "Dokter berhasil dihapus"}


# --- Endpoint untuk Jadwal (TAMBAHKAN INI) ---
@app.post(
    "/jadwal/", response_model=schemas.Jadwal, status_code=status.HTTP_201_CREATED
)
def create_jadwal(jadwal: schemas.JadwalCreate, db: Session = Depends(get_db)):
    db_jadwal = crud.create_jadwal(db=db, jadwal=jadwal)
    if db_jadwal is None:
        raise HTTPException(
            status_code=400, detail="Dokter dengan ID tersebut tidak ditemukan."
        )
    return db_jadwal


@app.get("/jadwal/", response_model=list[schemas.Jadwal])
def read_jadwals(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    jadwals = crud.get_jadwals(db, skip=skip, limit=limit)
    return jadwals


@app.get("/jadwal/{jadwal_id}", response_model=schemas.Jadwal)
def read_jadwal(jadwal_id: int, db: Session = Depends(get_db)):
    db_jadwal = crud.get_jadwal(db, jadwal_id=jadwal_id)
    if db_jadwal is None:
        raise HTTPException(status_code=404, detail="Jadwal tidak ditemukan")
    return db_jadwal


@app.delete("/jadwal/{jadwal_id}")
def delete_jadwal(jadwal_id: int, db: Session = Depends(get_db)):
    crud.delete_jadwal(db, jadwal_id=jadwal_id)
    return {"message": "Jadwal berhasil dihapus"}
