import sys
import os

def main():
    if len(sys.argv) < 2:
        sys.exit(1)
        
    input_file = sys.argv[1]
    output_file = input_file + ".mapped"
    
    if not os.path.exists(input_file):
        sys.exit(1)
        
    with open(input_file, 'r', encoding='utf-8') as f_in, open(output_file, 'w', encoding='utf-8') as f_out:
        for line in f_in:
            line = line.strip()
            if not line:
                continue
                
            # Formato esperado: fecha hora usuario accion
            # Ejemplo: 2026-07-08 07:45:10 pedro login
            parts = line.split()
            if len(parts) < 4:
                continue
                
            hora = parts[1]
            usuario = parts[2]
            
            # Condición: FUERA de horario laboral (Menor a 08:00:00 O Mayor a 18:00:00)
            # Nota: '18:00:00' exacto es el límite final laboral, por ende mayor estricto '> 18:00:00' es fuera de horario.
            if hora < "08:00:00" or hora > "18:00:00":
                f_out.write(f"{usuario}\t1\n")

if __name__ == "__main__":
    main()