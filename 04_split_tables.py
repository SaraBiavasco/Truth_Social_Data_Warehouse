import csv
import shutil
from pathlib import Path


def intero(valore):
    if valore == "":
        return ""
    return str(int(float(valore)))


def mb(valore):
    if valore == "":
        return ""
    return str(round(float(valore), 1))


# i dati si leggono da data/interim e i risultati si salvano in data/processed
ROOT = Path(__file__).resolve().parent.parent
cartella = ROOT / "data" / "interim"
cartella_output = ROOT / "data" / "processed"
cartella_output.mkdir(exist_ok=True)

file_events = cartella / "events.csv"
file_event_dates = cartella_output / "EventDates.csv"

colonne_event_dates = [
    "DateId",
    "MonthId",
    "EventDay",
    "EventMonth",
    "EventSeason",
    "EventYear"
]

date_trovate = {}

# crea il nuovo events senza le colonne spostate
with open(file_events, "r", encoding="utf-8", newline="") as file_input:

    lettore = csv.DictReader(file_input)

    # DateId rimane in events perché è la chiave esterna
    colonne_events = [
        "event_id",
        "event_type",
        "truth_id",
        "user_id",
        "DateId",
        "EventTime",
        "author",
        'hashtag',
        'MediaSizeMB'
    ]

    with open(cartella_output / "events.csv", "w", encoding="utf-8", newline="") as file_output:

        scrittore = csv.DictWriter(
            file_output,
            fieldnames=colonne_events
        )

        scrittore.writeheader()

        for riga in lettore:

            date_id = riga["DateId"]

            if date_id not in date_trovate:
                date_trovate[date_id] = {
                    "DateId": riga["DateId"],
                    "MonthId": riga["MonthId"],
                    "EventDay": riga["EventDay"],
                    "EventMonth": riga["EventMonth"],
                    "EventSeason": riga["EventSeason"],
                    "EventYear": riga["EventYear"]
                }

            nuova_riga = {
                colonna: riga[colonna]
                for colonna in colonne_events
            }
            nuova_riga["MediaSizeMB"] = mb(nuova_riga["MediaSizeMB"])

            scrittore.writerow(nuova_riga)

with open(file_event_dates, "w", encoding="utf-8", newline="") as file_output:

    scrittore = csv.DictWriter(
        file_output,
        fieldnames=colonne_event_dates
    )

    scrittore.writeheader()

    date_ordinate = sorted(
        date_trovate.values(),
        key=lambda riga: int(riga["DateId"])
    )

    scrittore.writerows(date_ordinate)

# -----


def pulisci_csv(nome_file, nome_output, colonna_id, colonne_da_rimuovere, formati):
    file_originale = cartella / nome_file
    file_pulito = cartella_output / nome_output

    id_gia_scritti = set()

    with open(
        file_originale, "r", encoding="utf-8", newline=""
    ) as file_input:

        lettore = csv.DictReader(file_input)

        colonne_da_mantenere = [
            colonna
            for colonna in lettore.fieldnames
            if colonna not in colonne_da_rimuovere
        ]

        # fine riga "\n" visto che la connessione truths dell'assignment 7 poi usa LF
        with open(
            file_pulito, "w", encoding="utf-8", newline=""
        ) as file_output:

            scrittore = csv.DictWriter(
                file_output,
                fieldnames=colonne_da_mantenere,
                lineterminator="\n"
            )

            scrittore.writeheader()

            for riga in lettore:
                valore_id = riga[colonna_id]

                # mantiene una sola riga per ogni ID
                if valore_id not in id_gia_scritti:
                    nuova_riga = {
                        colonna: riga[colonna]
                        for colonna in colonne_da_mantenere
                    }

                    # id interi senza float o notazione scientifica e con MB a solo un decimale
                    for colonna, formato in formati.items():
                        nuova_riga[colonna] = formato(nuova_riga[colonna])

                    scrittore.writerow(nuova_riga)
                    id_gia_scritti.add(valore_id)

    print(nome_output, "- righe rimaste:", len(id_gia_scritti))




pulisci_csv(
    nome_file="truth_definitivo_con_categorie.csv",
    nome_output="truths.csv",
    colonna_id="truth_id",
    colonne_da_rimuovere=['timestamp', 'stato', 'regione', 'post_timezone_et', 'like_count', 'retruth_count', 'reply_count', 'post_datetime'],
    formati={
        "user_id": intero,
        "truth_retruthed": intero,
        "OriginalTruthId": lambda valore: intero(valore) or "0",
        "MediaSizeMB": mb,
    }
)


# users non cambia si copia e basta
shutil.copy(cartella / "users.csv", cartella_output / "users.csv")
