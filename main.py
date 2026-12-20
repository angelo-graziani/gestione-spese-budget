import sqlite3, os
DB=os.path.join(os.path.dirname(__file__),"..","database","spese.db")
def conn():
    c=sqlite3.connect(DB); c.execute("PRAGMA foreign_keys=ON"); return c
def init():
    with open(os.path.join(os.path.dirname(__file__),"..","database","schema.sql")) as f: schema=f.read()
    c=conn(); c.executescript(schema); c.commit(); c.close()
def categorie():
    c=conn(); rows=c.execute("SELECT id,nome FROM categorie ORDER BY nome").fetchall(); c.close(); return rows
def menu():
    init()
    while True:
        print("\n1 Categorie  2 Aggiungi categoria  3 Nuova spesa  4 Budget  5 Report mese  0 Esci")
        s=input("Scelta: ").strip()
        if s=="0": break
        elif s=="1":
            for i,n in categorie(): print(i,n)
        elif s=="2":
            n=input("Nome categoria: ").strip()
            if n:
                c=conn()
                try: c.execute("INSERT INTO categorie(nome) VALUES(?)",(n,)); c.commit(); print("Aggiunta")
                except sqlite3.IntegrityError: print("Categoria gia presente")
                c.close()
        elif s=="3":
            try:
                imp=float(input("Importo: ").replace(",",".")); data=input("Data AAAA-MM-GG: "); desc=input("Descrizione: ")
                for i,n in categorie(): print(i,n)
                cat=int(input("Id categoria: "))
                c=conn(); c.execute("INSERT INTO spese(importo,data,descrizione,categoria_id) VALUES(?,?,?,?)",(imp,data,desc,cat)); c.commit(); c.close(); print("Spesa salvata")
            except Exception as e: print("Input non valido:",e)
        elif s=="4":
            try:
                mese=input("Mese AAAA-MM: ")
                for i,n in categorie(): print(i,n)
                cat=int(input("Id categoria: ")); imp=float(input("Budget: ").replace(",","."))
                c=conn(); c.execute("INSERT INTO budget(mese,categoria_id,importo) VALUES(?,?,?) ON CONFLICT(mese,categoria_id) DO UPDATE SET importo=excluded.importo",(mese,cat,imp)); c.commit(); c.close(); print("Budget salvato")
            except Exception as e: print("Input non valido:",e)
        elif s=="5":
            mese=input("Mese AAAA-MM: "); c=conn()
            tot=c.execute("SELECT COALESCE(SUM(importo),0) FROM spese WHERE substr(data,1,7)=?",(mese,)).fetchone()[0]
            print("Totale mese:",round(tot,2))
            for nome,somma,bud in c.execute("SELECT cat.nome,COALESCE(SUM(s.importo),0),COALESCE(b.importo,0) FROM categorie cat LEFT JOIN spese s ON s.categoria_id=cat.id AND substr(s.data,1,7)=? LEFT JOIN budget b ON b.categoria_id=cat.id AND b.mese=? GROUP BY cat.id",(mese,mese)):
                print(nome,"speso",round(somma,2),"budget",round(bud,2))
            print("Spese sopra 50 euro:")
            for d,desc,imp in c.execute("SELECT data,descrizione,importo FROM spese WHERE substr(data,1,7)=? AND importo>50 ORDER BY importo DESC",(mese,)): print(d,desc,imp)
            row=c.execute("SELECT cat.nome,SUM(s.importo) FROM spese s JOIN categorie cat ON cat.id=s.categoria_id WHERE substr(s.data,1,7)=? GROUP BY cat.id ORDER BY 2 DESC LIMIT 1",(mese,)).fetchone()
            if row: print("Categoria con spesa maggiore:",row[0],round(row[1],2))
            print("Media giornaliera:",round(tot/30,2))
            print("Andamento mensile:")
            for m,somma in c.execute("SELECT substr(data,1,7),SUM(importo) FROM spese GROUP BY 1 ORDER BY 1"): print(m,round(somma,2))
            c.close()
        else: print("Scelta non valida")
if __name__=="__main__": menu()
