from sqlalchemy import Column, Integer, String, Date, Enum, ForeignKey, Time
from database import Base
import enum
from sqlalchemy.orm import relationship


class JenisKelaminEnum(str, enum.Enum):
    L = "Laki-laki"
    P = "Perempuan"


class StatusEnum(str, enum.Enum):
    KONTRAK = "kontrak"
    TRAINING = "training"
    TETAP = "tetap"  # Saya asumsikan 'kartap' adalah 'tetap'


class Karyawan(Base):
    __tablename__ = "karyawans"

    id = Column(Integer, primary_key=True, index=True)
    nama = Column(String(100), nullable=False)
    tempat_lahir = Column(String(100))
    tanggal_lahir = Column(Date)
    posisi = Column(String(100))
    email = Column(String(100), unique=True, index=True, nullable=False)
    jenis_kelamin = Column(Enum(JenisKelaminEnum))
    tanggal_bergabung = Column(Date)
    status = Column(Enum(StatusEnum), default=StatusEnum.TRAINING)


##############################################################################
##############################################################################


class KondisiEnum(str, enum.Enum):
    BAIK = "baik"
    RUSAK_RINGAN = "rusak ringan"
    RUSAK_BERAT = "rusak berat"
    DALAM_PERBAIKAN = "dalam perbaikan"


class StatusInventarisEnum(str, enum.Enum):
    TERSEDIA = "tersedia"
    DIGUNAKAN = "digunakan"
    DIHAPUSKAN = "dihapuskan"


class Inventaris(Base):
    __tablename__ = "inventaris"

    id = Column(Integer, primary_key=True, index=True)
    nama_alat = Column(String(200), nullable=False)
    kategori = Column(String(100), nullable=False)
    merk = Column(String(100))
    model = Column(String(100))
    nomor_seri = Column(String(100), unique=False, index=True)
    karyawan_id = Column(Integer, ForeignKey("karyawans.id"), nullable=True)
    tanggal_pembelian = Column(Date)
    kondisi = Column(Enum(KondisiEnum), default=KondisiEnum.BAIK)
    status = Column(Enum(StatusInventarisEnum), default=StatusInventarisEnum.TERSEDIA)

    pemilik = relationship("Karyawan", backref="alat_inventaris")


##############################################################################
##############################################################################


class SpesialisEnum(str, enum.Enum):
    PENYAKIT_DALAM = "Penyakit Dalam"
    OBGYN = "Obgyn"
    BEDAH = "Bedah"
    SARAF = "Saraf"
    PARU = "Paru"
    ORTHOPEDI = "Orthopedi"
    LABORATORIUM = "Laboratorium"
    RADIOLOGI = "Radiologi"
    ANASTESI = "Anastesi"
    ANAK = "Anak"
    BEDAH_SYARAF = "Bedah Syaraf"


class HariEnum(str, enum.Enum):
    SENIN = "senin"
    SELASA = "selasa"
    RABU = "rabu"
    KAMIS = "kamis"
    JUMAT = "jumat"
    SABTU = "sabtu"


class Dokter(Base):
    __tablename__ = "dokters"

    id = Column(Integer, primary_key=True, index=True)
    nama = Column(String(100), nullable=False)
    spesialis = Column(Enum(SpesialisEnum), nullable=False)

    # Relasi untuk melihat jadwal dari objek dokter
    jadwal_praktek = relationship(
        "Jadwal", back_populates="dokter", cascade="all, delete-orphan"
    )


class Jadwal(Base):
    __tablename__ = "jadwals"

    id = Column(Integer, primary_key=True, index=True)
    dokter_id = Column(Integer, ForeignKey("dokters.id"), nullable=False)
    hari = Column(Enum(HariEnum), nullable=False)
    jam_mulai = Column(Time, nullable=False)
    jam_selesai = Column(Time, nullable=False)

    # Relasi untuk mengakses data dokter dari objek jadwal
    dokter = relationship("Dokter", back_populates="jadwal_praktek")
