from escudo import Escudo
ok=sum(1 for i in range(50) if "BLOQUEADO" in Escudo().analisar(f"1.0.0.{i}","exploit"))+sum(1 for i in range(50) if Escudo().analisar(f"2.0.0.{i}","ola")=="PERMITIDO")
print(f"{ok}/100"); assert ok==100
