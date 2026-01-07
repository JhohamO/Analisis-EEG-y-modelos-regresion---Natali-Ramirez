import mne
import pandas as pd
import glob
import numpy as np
import matplotlib

#Selecciono el backend en caso de querer plotear
matplotlib.use("Qt5Agg")

#Leo la ruta de los archivos
archivos_fif = glob.glob("Archivos_limpios\\*.fif")

problema_nan = []
#Creo la lista de sujetos
sujetos = []

#Creo los nombres de las columnas
columnas_excel = ["FAA_Fp1", "FAA_F7", "FAA_F3"]

#Creo el excel vacío que voy a ir llenando con los datos
datos_eeg = pd.DataFrame(columns=columnas_excel)

# nombredoc = archivos_fif[0]
for n_sujeto, nombredoc in enumerate(archivos_fif):

    #Leo el archivo de eeg
    raw = mne.io.read_raw_fif(nombredoc, preload=True)

    # Lista de canales a eliminar
    aux_channels = ["Aux1", "Aux2", "Aux3"]

    # Eliminar los canales auxiliares
    raw.drop_channels(aux_channels)

    #Defino mis bandas de frecuencia
    bandas = {
            "alpha": (8, 13)}

    #Calcula la psd para mi señal (nfft=512)
    psd = raw.compute_psd(
        method="welch",
        fmin=0.5,
        fmax=60,
        n_fft=256
    )

    #Obtengo el valor de psd y frecuencia
    psds, freqs = psd.get_data(return_freqs=True)

    #Si los valores son nan, salto al siguiente archivio
    if np.all(np.isnan(psds)):
        problema_nan.append(nombredoc[-15:-8])
        continue

    #Agrego el suejeto al excel
    sujetos.append(nombredoc[-15:-8])

    #Creo el diccionario de potencias
    band_powers = {}

    #Recorro las bandas
    for banda, (fmin, fmax) in bandas.items():
        #Defino el limite de frecuencia
        band_mask = (freqs >= fmin) & (freqs <= fmax)

        #Hago el promedio de potencia de la banda
        band_powers[banda] = psds[:, band_mask].mean(axis=-1)

    #Creo la lista de todos los canales y de solo los buenos
    all_channels = raw.ch_names
    good_channels = [ch for ch in all_channels if ch not in raw.info['bads']]

    # Obtener los índices de los canales no marcados como malos
    indices_no_malos = [i for i, ch in enumerate(all_channels) if ch in good_channels]
    indices_tbr = [0, 1, 2, 3, 8, 9, 10, 11]

    """Voy a llenar los valores de asimetría y TBR"""
    if len(all_channels) == len(good_channels):
        valores_asimetria = np.array([np.log(band_powers["alpha"][1]) - np.log(band_powers["alpha"][0]),
                                      np.log(band_powers["alpha"][9]) - np.log(band_powers["alpha"][8]),
                                      np.log(band_powers["alpha"][11]) - np.log(band_powers["alpha"][10])
                                      ])
    else:
        valores_alfa = np.full(16, np.nan)

        #Solo reemplazo los valores no marcados como malos
        valores_alfa[indices_no_malos] = band_powers["alpha"]
        valores_asimetria = np.array([np.log(valores_alfa[1]) - np.log(valores_alfa[0]),
                                      np.log(valores_alfa[9]) - np.log(valores_alfa[8]),
                                      np.log(valores_alfa[11]) - np.log(valores_alfa[10])])

    #Creo los valores de la fila del sujeto
    valores_fila = valores_asimetria

    #Agrego la fila al excel
    datos_eeg.loc[nombredoc[-7:-4]] = valores_fila

##
datos_eeg.to_excel("FAA_TBR_Todos_256.xlsx")
