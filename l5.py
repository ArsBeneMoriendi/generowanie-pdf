from fpdf import FPDF
from fpdf.enums import XPos, YPos
import glob

#Zdefiniowanie wymiarow kartki A4
A4W = 210
A4H = 297
#Utworzenie obiektu klasy FPDF
pdf = FPDF()
#Dodanie strony do pliku pdf
pdf.add_page()
#Dodanie czcionki do projektu
pdf.add_font('DejaVu', '', 'DejaVuSansCondensed.ttf', uni=True)
pdf.add_font('DejaVu', 'B', 'DejaVuSansCondensed-Bold.ttf', uni=True)

#Dodanie linijki z czcionką w rozmiarze 32, dla chętnych w dowolnym kolorze o treści 
# “Oferta biura podróży…”. Kolor definiujemy w wartościach RGB
pdf.set_font('DejaVu', size=32)
pdf.set_text_color(255,0,0)
pdf.text(x=40, y=20 ,text="Oferta biura Huricane Trave's")

#Dodanie na środku strony loga biura podróży. Logo powinno być 
# kwadratem o boku długości połowy szerokości kartki A4.
pdf.image("logo.png",  x =A4W*0.25, y =A4W*0.25, w=A4W*0.5, h=A4W*0.5)

#-Dodanie tekstu czcionką 24 “Oferta wycieczki - …”
pdf.set_text_color(0,0,0)
pdf.set_font('DejaVu', size=24)
pdf.text(x = 40, y = A4W*0.75+20, text="Oferta wycieczki - Słońce pustyni")


#Dodanie w rogu na dole strony informacji iż oferta została utworzona 
# automatycznie z użyciem pythona i AI, czcionką 8.
pdf.set_font('DejaVu', size=8)
pdf.text(x = 10, y = A4H - 20,text="Oferta powstała z użyciem Pythona i sztucznej inteligencji")

#Stworzenie listy atrakcji
list_of_atractions = ["Atrakcja"]


#W pętli wczytaj nazwy wszystkich plików znajdujących się w folderze atrakcje_grafiki.
for image_path in glob.glob("atrakcje_grafiki/*"):
    #Na podstawie nazw plików wygeneruj nazwy atrakcji.
    atraction = image_path[:-4].replace("atrakcje_grafiki\\","")
    list_of_atractions.append(atraction.replace('_',' ').capitalize())
    #Na podstawie nazw atrakcji wygeneruj ścieżki do opisów atrakcji.
    text_path = f"atrakcje_opisy/{atraction}.txt"
    #Dla każdej z atrakcji dodaj nową stronę do pliku pdf
    pdf.add_page()
    #Czcionką 24 na górze strony dodaj nazwę atrakcji
    pdf.set_font('DejaVu', size=24)
    pdf.cell(200, 20, text= f"Nazwa atrakcji : {atraction.replace('_',' ').capitalize()}", new_x = XPos.LEFT, new_y=YPos.NEXT, align="C")    
    #Umieść grafikę z atrakcją
    pdf.cell(200, 10, link=pdf.image(f"{image_path}", w=195, h=120),new_x = XPos.LEFT, new_y=YPos.NEXT, align="L")
    #Wczytaj opis atrakcji z pliku
    pdf.set_font('DejaVu', size=12)
    #Dodaj opis atrakcji do pliku pdf pod grafiką 
    with open(text_path, "r", encoding="utf-8") as file:
        description = file.read()
    pdf.multi_cell(200, 10, text= f"Opis atrakcji : {description}", new_x = XPos.LEFT, new_y=YPos.NEXT, align="L")    


#Stworzenie list czasu i kosztu
list_of_times = ["Cena", "16h", "8h", "12h", "14h", "4h"]
list_of_costs = ["Czas", "1500PLN", "700PLN", "1000PLN", "1200PLN", "200PLN"]

#Dodanie strony i nagłówka dla tabeli atrakcji
pdf.add_page()
pdf.set_font('DejaVu', size=24)
pdf.cell(200, 20, text= "Ceny atrakcji", new_x = XPos.LEFT, new_y=YPos.NEXT, align="C")    


#Dodawanie w pętli kolejnych wierszy tabeli
pdf.set_font("DejaVu", size=12)
with pdf.table(line_height=pdf.font_size, padding=2) as table:
    for atr,cost,time in zip(list_of_atractions, list_of_costs, list_of_times):
        rows = table.row()
        for element in(atr,cost,time):
            rows.cell(element)
pdf.output("Oferta_biura_podrozy.pdf")