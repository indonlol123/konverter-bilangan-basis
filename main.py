"""CLI Python konverter bilangan antar basis: biner, oktal, desimal, dan heksadesimal."""
import argparse
def konversi(nilai,dari,ke):
    desimal=int(nilai,dari)
    if ke==2: return bin(desimal)[2:]
    if ke==8: return oct(desimal)[2:]
    if ke==16: return hex(desimal)[2:].upper()
    return str(desimal)
def main():
    p=argparse.ArgumentParser(description="Konverter basis bilangan"); p.add_argument("nilai"); p.add_argument("dari",type=int); p.add_argument("ke",type=int); a=p.parse_args()
    print(konversi(a.nilai,a.dari,a.ke))
if __name__=="__main__": main()
