# -*- coding: utf-8 -*-
"""
Created on Thu Jun 17 16:55:15 2021

@author: carlo
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import matplotlib.ticker as ticker


#load data into a DataFrame object:

#leggere da FILE

# GRAFICO COMPLESSIVO

PrimaryEnergyPerPerson = pd.read_csv('primary-energy-use-per-person.csv')
PrimaryEnergyTotal = pd.read_csv('primary-energy-use.csv')

Years=PrimaryEnergyPerPerson["Year"].values
TotalEnergy=PrimaryEnergyTotal["TotalEnergySupply"].values
EnergyPerCapita=PrimaryEnergyPerPerson["EnergySupplyPerPerson"].values

plt.plot(Years,TotalEnergy)
plt.title("Consumo mondiale di Energia Primaria")
plt.xlabel("anno")
plt.ylabel("Energia (TWh)")
plt.gca().xaxis.set_major_locator(ticker.MultipleLocator(50))
plt.gca().xaxis.set_minor_locator(ticker.MultipleLocator(10))
plt.grid(which="both")
plt.show()


plt.plot(Years,EnergyPerCapita)
plt.title("Consumo mondiale di Energia Primaria PRO CAPITE")
plt.xlabel("anno")
plt.ylabel("Energia (kWh)")
plt.gca().xaxis.set_major_locator(ticker.MultipleLocator(50))
plt.gca().xaxis.set_minor_locator(ticker.MultipleLocator(10))
plt.grid(which="both")
plt.show()

#-----------------------------divisi per Paesi------------------------

CinaPP = pd.read_csv('primary-energy-use-China-Per-Person.csv')
CinaTime=CinaPP["Year"].values
CinaEnergyPP=CinaPP["EnergySupplyPerPerson"].values

EstoniaPP = pd.read_csv('primary-energy-use-Estonia-Per-Person.csv')
EstoniaTime=EstoniaPP["Year"].values
EstoniaEnergyPP=EstoniaPP["EnergySupplyPerPerson"].values

UnioneEuropeaPP = pd.read_csv('primary-energy-use-EuropeanUnion-Per-Person.csv')
UnioneEuropeaTime=UnioneEuropeaPP["Year"].values
UnioneEuropeaEnergyPP=UnioneEuropeaPP["EnergySupplyPerPerson"].values

IslandaPP = pd.read_csv('primary-energy-use-Iceland-Per-Person.csv')
IslandaTime=IslandaPP["Year"].values
IslandaEnergyPP=IslandaPP["EnergySupplyPerPerson"].values

IndiaPP = pd.read_csv('primary-energy-use-India-Per-Person.csv')
IndiaTime=IndiaPP["Year"].values
IndiaEnergyPP=IndiaPP["EnergySupplyPerPerson"].values

ItaliaPP = pd.read_csv('primary-energy-use-Italy-Per-Person.csv')
ItaliaTime=ItaliaPP["Year"].values
ItaliaEnergyPP=ItaliaPP["EnergySupplyPerPerson"].values

KuwaitPP = pd.read_csv('primary-energy-use-Kuwait-Per-Person.csv')
KuwaitTime=KuwaitPP["Year"].values
KuwaitEnergyPP=KuwaitPP["EnergySupplyPerPerson"].values

LettoniaPP = pd.read_csv('primary-energy-use-Latvia-Per-Person.csv')
LettoniaTime=LettoniaPP["Year"].values
LettoniaEnergyPP=LettoniaPP["EnergySupplyPerPerson"].values

RussiaPP = pd.read_csv('primary-energy-use-Russia-Per-Person.csv')
RussiaTime=RussiaPP["Year"].values
RussiaEnergyPP=RussiaPP["EnergySupplyPerPerson"].values

ArabiaSauditaPP = pd.read_csv('primary-energy-use-SaudiArabia-Per-Person.csv')
ArabiaSauditaTime=ArabiaSauditaPP["Year"].values
ArabiaSauditaEnergyPP=ArabiaSauditaPP["EnergySupplyPerPerson"].values

UcrainaPP = pd.read_csv('primary-energy-use-Ukraine-Per-Person.csv')
UcrainaTime=UcrainaPP["Year"].values
UcrainaEnergyPP=UcrainaPP["EnergySupplyPerPerson"].values

EmiratiArabiUnitiPP = pd.read_csv('primary-energy-use-UnitedArabeEmirates-Per-Person.csv')
EmiratiArabiUnitiTime=EmiratiArabiUnitiPP["Year"].values
EmiratiArabiUnitiEnergyPP=EmiratiArabiUnitiPP["EnergySupplyPerPerson"].values

USAPP = pd.read_csv('primary-energy-use-USA-Per-Person.csv')
USATime=USAPP["Year"].values
USAEnergyPP=USAPP["EnergySupplyPerPerson"].values

URSSPP = pd.read_csv('primary-energy-use-USSR-Per-Person.csv')
URSSTime=URSSPP["Year"].values
URSSEnergyPP=URSSPP["EnergySupplyPerPerson"].values

plt.plot(CinaTime,CinaEnergyPP,label="Cina")
plt.plot(IndiaTime,IndiaEnergyPP,label="India")
plt.plot(ItaliaTime,ItaliaEnergyPP,label="Italia")
plt.plot(USATime,USAEnergyPP,label="USA")
plt.plot(UnioneEuropeaTime,UnioneEuropeaEnergyPP,label="Unione Europea")
plt.title("Consumo di Energia Primaria PRO CAPITE")
plt.xlabel("anno")
plt.ylabel("Energia (kWh)")
plt.legend()
plt.grid()
plt.show()


plt.plot(URSSTime,URSSEnergyPP,label="URSS")
plt.plot(EstoniaTime,EstoniaEnergyPP,label="Estonia")
plt.plot(LettoniaTime,LettoniaEnergyPP,label="Lettonia")
plt.plot(RussiaTime,RussiaEnergyPP,label="Russia")
plt.plot(UcrainaTime,UcrainaEnergyPP,label="Ucraina")
plt.title("Consumo di Energia Primaria PRO CAPITE")
plt.xlabel("anno")
plt.ylabel("Energia (kWh)")
plt.legend()
plt.grid()
plt.show()

plt.plot(IslandaTime,IslandaEnergyPP,label="Islanda")
plt.plot(KuwaitTime,KuwaitEnergyPP,label="Kuwait")
plt.plot(ArabiaSauditaTime,ArabiaSauditaEnergyPP,label="Arabia Saudita")
plt.plot(EmiratiArabiUnitiTime,EmiratiArabiUnitiEnergyPP,label="Emirati Arabi Uniti")
plt.plot(UnioneEuropeaTime,UnioneEuropeaEnergyPP,label="Unione Europea")
plt.title("Consumo di Energia Primaria PRO CAPITE")
plt.xlabel("anno")
plt.ylabel("Energia (kWh)")
plt.legend()
plt.grid()
plt.show()



"""


for country in Countries:
    Expences=LifeHealthExp2[LifeHealthExp2["Entity"]==country][LifeHealthExp2["Year"]<=2000]["HealthExpenditurePerCapita"].values
    Life=LifeHealthExp2[LifeHealthExp2["Entity"]==country][LifeHealthExp2["Year"]<=2000]["LifeExpectancy"].values
    plt.plot(Expences,Life,'.r')
    plt.xlim([0,13000])
    plt.ylim([50,86])
for country in Countries:
    Expences=LifeHealthExp2[LifeHealthExp2["Entity"]==country][LifeHealthExp2["Year"]>2000]["HealthExpenditurePerCapita"].values
    Life=LifeHealthExp2[LifeHealthExp2["Entity"]==country][LifeHealthExp2["Year"]>2000]["LifeExpectancy"].values
    plt.plot(Expences,Life,'.b')
    plt.xlim([0,13000])
    plt.ylim([50,86])

plt.title("Spesa sanitaria e aspettativa di vita (1970-2000)")
plt.xlabel("Spesa sanitaria procapite ($)")
plt.ylabel("Asp. vita alla nascita")
plt.grid()
plt.show()

#---------Fit a mano con logistica-----------------------------
def logistic(t):
    # y=k/(1+exp(-r(t-t0)))
    t0=-1800
    k=81.5
    r=0.0008
    y=k/(1+np.exp(-r*(t-t0)))
    return y

def logarithmic(t):
    #y=alpha + beta log(t)
    alpha=45
    beta=4.2
    y=alpha + beta * np.log(t)
    return y

def hyperbolic(t):
    #y=kh/(t-t0)+y0
    kh=-20000
    t0=-1000
    y0=84
    y=kh/(t-t0)+y0
    return y

ageTh1=[] #logistica
ageTh2=[] #logaritmica
ageTh3=[] #iperbolica
times=np.linspace(0,11000,200)
for t in times:
    ageTh1.append(logistic(t))
    ageTh2.append(logarithmic(t))
    ageTh3.append(hyperbolic(t))
ageTh1=np.array(ageTh1)
ageTh2=np.array(ageTh2)
ageTh3=np.array(ageTh3)

for country in Countries:
    Expences=LifeHealthExp2[LifeHealthExp2["Entity"]==country]["HealthExpenditurePerCapita"].values
    Life=LifeHealthExp2[LifeHealthExp2["Entity"]==country]["LifeExpectancy"].values
    plt.plot(Expences,Life,'.r')
    
    plt.xlim([0,13000])
    plt.ylim([50,86])

plt.plot(times,ageTh1,'b',label="logistic")
plt.plot(times,ageTh2,'g',label="logarithmic")
plt.plot(times,ageTh3,'y',label="hyperbolic")
plt.legend()
plt.title("Spesa sanitaria e aspettativa di vita")
plt.xlabel("Spesa sanitaria procapite ($)")
plt.ylabel("Asp. vita alla nascita")
plt.grid()
plt.show()

LifeHealthExp3 = pd.read_csv('LifeVsHealthExpenditureDataNoOutliers.csv')

spesaPasso=200
ExpenceDots=[]
LifeDots=[]
yerror=[]
for spesa in range(0,8000,spesaPasso):
    Expences=LifeHealthExp3[LifeHealthExp3["HealthExpenditurePerCapita"]<=spesa+spesaPasso/2][LifeHealthExp3["HealthExpenditurePerCapita"]>spesa-spesaPasso/2]["HealthExpenditurePerCapita"].values
    Life=LifeHealthExp3[LifeHealthExp3["HealthExpenditurePerCapita"]<=spesa+spesaPasso/2][LifeHealthExp3["HealthExpenditurePerCapita"]>spesa-spesaPasso/2]["LifeExpectancy"].values
    ExpenceDots.append(spesa)
    LifeDots.append(np.mean(Life))
    Lifemax=np.max(Life)
    Lifemin=np.min(Life)
    dLife=(Lifemax-Lifemin)/2
    yerror.append(dLife)
    
plt.errorbar(ExpenceDots,LifeDots,yerr=yerror, fmt='.',color='r')
plt.xlim([0,13000])
plt.ylim([50,86])
plt.title("Spesa sanitaria e aspettativa di vita")
plt.xlabel("Spesa sanitaria procapite ($)")
plt.ylabel("Asp. vita alla nascita")
plt.grid()
plt.show()

plt.errorbar(ExpenceDots,LifeDots,yerr=yerror, fmt='.',color='r')
plt.plot(times,ageTh1,'b',label="logistic")
plt.xlim([0,13000])
plt.ylim([50,86])
plt.title("Spesa sanitaria e aspettativa di vita")
plt.xlabel("Spesa sanitaria procapite ($)")
plt.ylabel("Asp. vita alla nascita")
plt.legend()
plt.grid()
plt.show()

plt.errorbar(ExpenceDots,LifeDots,yerr=yerror, fmt='.',color='r')
plt.plot(times,ageTh2,'g',label="logarithmic")
plt.xlim([0,13000])
plt.ylim([50,86])
plt.title("Spesa sanitaria e aspettativa di vita")
plt.xlabel("Spesa sanitaria procapite ($)")
plt.ylabel("Asp. vita alla nascita")
plt.legend()
plt.grid()
plt.show()

plt.errorbar(ExpenceDots,LifeDots,yerr=yerror, fmt='.',color='r')
plt.plot(times,ageTh3,'y',label="hyperbolic")
plt.xlim([0,13000])
plt.ylim([50,86])
plt.title("Spesa sanitaria e aspettativa di vita")
plt.xlabel("Spesa sanitaria procapite ($)")
plt.ylabel("Asp. vita alla nascita")
plt.legend()
plt.grid()
plt.show()

plt.errorbar(ExpenceDots,LifeDots,yerr=yerror, fmt='.',color='r')
plt.plot(times,ageTh1,'b',label="logistic")
plt.plot(times,ageTh2,'g',label="logarithmic")
plt.plot(times,ageTh3,'y',label="hyperbolic")
plt.xlim([0,13000])
plt.ylim([50,86])
plt.title("Spesa sanitaria e aspettativa di vita")
plt.xlabel("Spesa sanitaria procapite ($)")
plt.ylabel("Asp. vita alla nascita")
plt.legend()
plt.grid()
plt.show()
"""

