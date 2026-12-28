#Εισαγωγή των απαραίτητων βιβλιοθηκών
import pandas as pd #Βιβλιοθήκη για τη διαχείριση δεδομένων σε μορφή πινάκων
import matplotlib.pyplot as plt #Βιβλιοθήκη για τη δημιουργία γραφημάτων

#Φόρτωση του πρώτου dataset από το αρχείο 'owid-covid-data.csv'
csv_file = 'owid-covid-data.csv'
data2 = pd.read_csv(csv_file)

#Μετατροπή της στήλης 'date' σε αντικείμενα datetime
data2['date'] = pd.to_datetime(data2['date'])

#Δημιουργία στήλης 'year' με το έτος της κάθε ημερομηνίας
data2['year'] = data2['date'].dt.year

#Εξαγωγή των ετών από τα δεδομένα
years = data2['year']

#Μετατροπή των στοιχείων στη στήλη 'total_deaths' σε αριθμούς
#η παράμετρος errors='coerce' χρησιμοποιείται κατά τη μετατροπή της στήλης για την εξασφάλιση ορθών αποτελεσμάτων 
total_deaths = pd.to_numeric(data2['total_deaths'], errors='coerce')

#Ομαδοποίηση των συνολικών θανάτων ανά έτος και υπολογισμός του συνόλου τους
total_deaths_per_year = total_deaths.groupby(years).sum()

#Φόρτωση του δεύτερου dataset από το αρχείο 'owid-covid-data-gr.csv'
csv_file = 'owid-covid-data-gr.csv'
data = pd.read_csv(csv_file)

#Μετατροπή της στήλης 'date' σε αντικείμενα datetime
data['date'] = pd.to_datetime(data['date'])

#Δημιουργία στήλης 'month' με τον μήνα της κάθε ημερομηνίας
data['month'] = data['date'].dt.to_period('M')

#Ομαδοποίηση των δεδομένων ανά μήνα και υπολογισμός του συνόλου των νέων κρουσμάτων
monthly_data = data.groupby('month')['new_cases'].sum()


#Φόρτωση του τρίτου dataset από το αρχείο 'europe_covid.csv'
file_path = 'europe_covid.csv'
data3 = pd.read_csv(file_path)

#Επιλογή μόνο των στηλών που μας ενδιαφέρουν από το τρίτο dataset
subset_columns = ['Total Deaths', 'Total Recovered', 'Active Cases']

#Δημιουργία των subplots στο σχήμα 
fig, axes = plt.subplots(nrows=2, ncols=2, figsize=(15, 12))

#Πρώτο γράφημα (Bar chart) - Συνολικοί θάνατοι ανά έτος παγκοσμίως
total_deaths_per_year.plot(kind='bar', color='purple', ax=axes[0, 0])
axes[0, 0].set_title('Total Deaths per Year Globally')
axes[0, 0].set_xlabel('Year')
axes[0, 0].set_ylabel('Total Deaths')

#Δεύτερο γράφημα (Line plot) - Νέα κρούσματα ανά μήνα στην Ελλάδα
monthly_data.plot(kind='line', ax=axes[0, 1], color='blue')
axes[0, 1].set_xlabel('Month')
axes[0, 1].set_ylabel('Count')
axes[0, 1].set_title('New Cases per Month in Greece')

#Τρίτο γράφημα (Pie chart) - Συνολικά δεδομένα COVID-19 σε ευρωπαϊκές χώρες
data3[subset_columns].sum().plot(kind='pie', autopct='%1.1f%%', startangle=140, ax=axes[1, 0], colors=['lightcoral', 'lightgreen', 'lightskyblue'])
axes[1, 0].set_title('COVID-19 Data in European Countries')

#Αφαίρεση του τέταρτου τεταρτημορίου
fig.delaxes(axes[1, 1])

#Ρύθμιση της διάταξης των γραφημάτων για καλύτερη εμφάνιση
plt.tight_layout()

#Εμφάνιση των γραφημάτων
plt.show()