import csv

def csv_line_generator(file_path):
    """ Wczytujemy linijke po linijce """
    with open(file_path, newline='') as f:
        reader = csv.reader(f)
        for row in reader:
            yield row


def process_csv(input_file, values_file="values.csv", missing_file="missing_values.csv"):
    with open(values_file, 'w', newline='') as vf, open(missing_file, 'w', newline='') as mf:
        values_writer = csv.writer(vf)
        missing_writer = csv.writer(mf)

        for row in csv_line_generator(input_file):
            num = row[0]
            data = row[1:]           

            missing_indices = [i+1 for i, val in enumerate(data) if val == '-']
        
            if len(missing_indices) > 0:
                missing_writer.writerow([num] + missing_indices)

            total = sum([float(val) for val in data if val != '-'])
            avg = total/(7 - len(missing_indices)) if len(missing_indices) < 7 else 0

            values_writer.writerow([num, total, avg])
