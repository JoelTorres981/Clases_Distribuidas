import os
import sys

def main():
    splits_dir = "splits"
    access_counts = {}
    
    if not os.path.exists(splits_dir):
        sys.exit(1)
        
    # Recolectar datos mapeados de los 4 mappers
    for filename in os.listdir(splits_dir):
        if filename.endswith(".mapped"):
            file_path = os.path.join(splits_dir, filename)
            with open(file_path, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        user, count = line.split('\t', 1)
                        access_counts[user] = access_counts.get(user, 0) + int(count)
                    except ValueError:
                        continue
                        
    # Imprimir la salida final en el formato exacto requerido
    print("\n======= ACCESOS FUERA DE HORARIO LABORAL =======")
    for user in sorted(access_counts.keys()):
        print(f"{user} {access_counts[user]}")
    print("=================================================\n")

if __name__ == "__main__":
    main()