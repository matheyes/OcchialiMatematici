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

PrimaryEnergyMixTotal = pd.read_csv('global-primary-energy-by-sourceWorld.csv')

Years=PrimaryEnergyMixTotal["Year"].values
OtherRenewables=PrimaryEnergyMixTotal["OtherRenewables"].values
Biofuels=PrimaryEnergyMixTotal["Biofuels"].values
Solar=PrimaryEnergyMixTotal["Solar"].values
Wind=PrimaryEnergyMixTotal["Wind"].values
Hydropower=PrimaryEnergyMixTotal["Hydropower"].values
Nuclear=PrimaryEnergyMixTotal["Nuclear"].values
Gas=PrimaryEnergyMixTotal["Gas"].values
Oil=PrimaryEnergyMixTotal["Oil"].values
Coal=PrimaryEnergyMixTotal["Coal"].values
TraditionalBiomass=PrimaryEnergyMixTotal["TraditionalBiomass"].values

plt.plot(Years,OtherRenewables,label="Other Renewables")
plt.plot(Years,Biofuels,label="Biofuels")
plt.plot(Years,Solar,label="Solar")
plt.plot(Years,Wind,label="Wind")
plt.plot(Years,Hydropower,label="Hydropower")
plt.plot(Years,Nuclear,label="Nuclear")
plt.plot(Years,Gas,label="Gas")
plt.plot(Years,Oil,label="Oil")
plt.plot(Years,Coal,label="Coal")
plt.plot(Years,TraditionalBiomass,label="Traditional Biomass")
plt.title("Consumo mondiale di Energia Primaria per fonti")
plt.legend()
plt.xlabel("anno")
plt.ylabel("Energia (TWh)")
plt.grid(which="both")
plt.show()

OtherRenewables[OtherRenewables <= 0] = np.nan
plt.semilogy(Years,OtherRenewables,label="Other Renewables")
Biofuels[Biofuels < 1e-10] = np.nan
plt.semilogy(Years,Biofuels,label="Biofuels")
Solar[Solar < 1e-10] = np.nan
plt.semilogy(Years,Solar,label="Solar")
Wind[Wind < 1e-10] = np.nan
plt.semilogy(Years,Wind,label="Wind")
Hydropower[Hydropower < 1e-10] = np.nan
plt.semilogy(Years,Hydropower,label="Hydropower")
Nuclear[Nuclear < 1e-10] = np.nan
plt.semilogy(Years,Nuclear,label="Nuclear")
Gas[Gas < 1e-10] = np.nan
plt.semilogy(Years,Gas,label="Gas")
Oil[Oil < 1e-10] = np.nan
plt.semilogy(Years,Oil,label="Oil")
Coal[Coal < 1e-10] = np.nan
plt.semilogy(Years,Coal,label="Coal")
#TraditionalBiomass[TraditionalBiomass < 1e-10] = np.nan
plt.semilogy(Years,TraditionalBiomass,label="Traditional Biomass")
plt.title("Consumo mondiale di Energia Primaria per fonti")
plt.legend()
plt.xlabel("anno")
plt.ylabel("Energia (TWh)")
#plt.gca().xaxis.set_major_locator(ticker.MultipleLocator(50))
#plt.gca().xaxis.set_minor_locator(ticker.MultipleLocator(10))
plt.grid(which="both")
plt.show()

Years2000=PrimaryEnergyMixTotal[PrimaryEnergyMixTotal["Year"]>=2010]["Year"].values
Solar2000=PrimaryEnergyMixTotal[PrimaryEnergyMixTotal["Year"]>=2010]["Solar"].values
Wind2000=PrimaryEnergyMixTotal[PrimaryEnergyMixTotal["Year"]>=2010]["Wind"].values
Gas2000=PrimaryEnergyMixTotal[PrimaryEnergyMixTotal["Year"]>=2010]["Gas"].values
Oil2000=PrimaryEnergyMixTotal[PrimaryEnergyMixTotal["Year"]>=2010]["Oil"].values
Coal2000=PrimaryEnergyMixTotal[PrimaryEnergyMixTotal["Year"]>=2010]["Coal"].values


plt.semilogy(Years2000,Solar2000,label="Solar")
plt.semilogy(Years2000,Wind2000,label="Wind")
plt.semilogy(Years2000,Gas2000,label="Gas")
plt.semilogy(Years2000,Oil2000,label="Oil")
plt.semilogy(Years2000,Coal2000,label="Coal")
plt.title("Consumo mondiale di Energia Primaria per fonti")
plt.legend()
plt.xlabel("anno")
plt.ylabel("Energia (TWh)")
plt.grid(which="both")
plt.show()

#FIT SUL GRAFICO LOGARITMICO

X=Years2000
ATX=min(X)
BTX=max(X)+20
XMedia=np.mean(X)
#------------------
YS=Solar2000
LogY=np.log10(YS)
LogYMedia=np.mean(LogY)
Covar=(X-XMedia)*(LogY-LogYMedia)
sigma2XX=np.std(X)**2
sigma2XY=np.mean(Covar)

b=sigma2XY/sigma2XX
a=LogYMedia-b*XMedia

ATYS=10**(a+b*ATX)
BTYS=10**(a+b*BTX)
#------------------
YW=Wind2000
LogY=np.log10(YW)
LogYMedia=np.mean(LogY)
Covar=(X-XMedia)*(LogY-LogYMedia)
sigma2XX=np.std(X)**2
sigma2XY=np.mean(Covar)

b=sigma2XY/sigma2XX
a=LogYMedia-b*XMedia

ATYW=10**(a+b*ATX)
BTYW=10**(a+b*BTX)
#------------------
YG=Gas2000
LogY=np.log10(YG)
LogYMedia=np.mean(LogY)
Covar=(X-XMedia)*(LogY-LogYMedia)
sigma2XX=np.std(X)**2
sigma2XY=np.mean(Covar)

b=sigma2XY/sigma2XX
a=LogYMedia-b*XMedia

ATYG=10**(a+b*ATX)
BTYG=10**(a+b*BTX)
#------------------
YO=Oil2000
LogY=np.log10(YO)
LogYMedia=np.mean(LogY)
Covar=(X-XMedia)*(LogY-LogYMedia)
sigma2XX=np.std(X)**2
sigma2XY=np.mean(Covar)

b=sigma2XY/sigma2XX
a=LogYMedia-b*XMedia
ATYO=10**(a+b*ATX)
BTYO=10**(a+b*BTX)

#------------------
YC=Coal2000
LogY=np.log10(YC)
LogYMedia=np.mean(LogY)
Covar=(X-XMedia)*(LogY-LogYMedia)
sigma2XX=np.std(X)**2
sigma2XY=np.mean(Covar)

b=sigma2XY/sigma2XX
a=LogYMedia-b*XMedia

ATYC=10**(a+b*ATX)
BTYC=10**(a+b*BTX)
#------------------


plt.semilogy(X,YS,".",label="solar",color="orange")
plt.semilogy([ATX,BTX],[ATYS,BTYS],"--",color="orange")
plt.semilogy(X,YW,".c",label="wind")
plt.semilogy([ATX,BTX],[ATYW,BTYW],"--c")
plt.semilogy(X,YG,"g.",label="gas")
plt.semilogy([ATX,BTX],[ATYG,BTYG],"g--")
plt.semilogy(X,YO,"b.",label="oil")
plt.semilogy([ATX,BTX],[ATYO,BTYO],"b--")
plt.semilogy(X,YC,"k.",label="coal")
plt.semilogy([ATX,BTX],[ATYC,BTYC],"k--")
plt.title("La rincorsa")
plt.xlabel("anno")
plt.ylabel("E (TWh)")
plt.legend()
plt.grid(True, which="both")
plt.show()

#-----------------------------divisi per Paesi------------------------
PrimaryEnergyMixCountries = pd.read_csv('global-primary-energy-by-source-PerCountry.csv')

Countries=["ITA","JPN","USA","FRA","ESP","FIN","DEU","ISL","IRN","IRQ","KWT","RUS","SAU","CHN"]
for country in Countries:
    Years=PrimaryEnergyMixCountries[PrimaryEnergyMixCountries["Code"]==country]["Year"].values
    OtherRenewables=PrimaryEnergyMixCountries[PrimaryEnergyMixCountries["Code"]==country]["OtherRenewables"].values
    Biofuels=PrimaryEnergyMixCountries[PrimaryEnergyMixCountries["Code"]==country]["Biofuels"].values
    Solar=PrimaryEnergyMixCountries[PrimaryEnergyMixCountries["Code"]==country]["Solar"].values
    Wind=PrimaryEnergyMixCountries[PrimaryEnergyMixCountries["Code"]==country]["Wind"].values
    Hydropower=PrimaryEnergyMixCountries[PrimaryEnergyMixCountries["Code"]==country]["Hydropower"].values
    Nuclear=PrimaryEnergyMixCountries[PrimaryEnergyMixCountries["Code"]==country]["Nuclear"].values
    Gas=PrimaryEnergyMixCountries[PrimaryEnergyMixCountries["Code"]==country]["Gas"].values
    Oil=PrimaryEnergyMixCountries[PrimaryEnergyMixCountries["Code"]==country]["Oil"].values
    Coal=PrimaryEnergyMixCountries[PrimaryEnergyMixCountries["Code"]==country]["Coal"].values
    TraditionalBiomass=PrimaryEnergyMixCountries[PrimaryEnergyMixCountries["Code"]==country]["TraditionalBiomass"].values

    OtherRenewables[OtherRenewables <= 0] = np.nan
    plt.semilogy(Years,OtherRenewables,label="Other Renewables")
    Biofuels[Biofuels < 1e-10] = np.nan
    plt.semilogy(Years,Biofuels,label="Biofuels")
    Solar[Solar < 1e-10] = np.nan
    plt.semilogy(Years,Solar,label="Solar")
    Wind[Wind < 1e-10] = np.nan
    plt.semilogy(Years,Wind,label="Wind")
    Hydropower[Hydropower < 1e-10] = np.nan
    plt.semilogy(Years,Hydropower,label="Hydropower")
    Nuclear[Nuclear < 1e-10] = np.nan
    plt.semilogy(Years,Nuclear,label="Nuclear")
    Gas[Gas < 1e-10] = np.nan
    plt.semilogy(Years,Gas,label="Gas")
    Oil[Oil < 1e-10] = np.nan
    plt.semilogy(Years,Oil,label="Oil")
    Coal[Coal < 1e-10] = np.nan
    plt.semilogy(Years,Coal,label="Coal")
    #TraditionalBiomass[TraditionalBiomass < 1e-10] = np.nan
    plt.semilogy(Years,TraditionalBiomass,label="Traditional Biomass")
    """
    plt.plot(Years,OtherRenewables,label="Other Renewables")
    plt.plot(Years,Biofuels,label="Biofuels")
    plt.plot(Years,Solar,label="Solar")
    plt.plot(Years,Wind,label="Wind")
    plt.plot(Years,Hydropower,label="Hydropower")
    plt.plot(Years,Nuclear,label="Nuclear")
    plt.plot(Years,Gas,label="Gas")
    plt.plot(Years,Oil,label="Oil")
    plt.plot(Years,Coal,label="Coal")
    plt.plot(Years,TraditionalBiomass,label="Traditional Biomass")
    """
    Paese=PrimaryEnergyMixCountries[PrimaryEnergyMixCountries["Code"]==country]["Entity"].values[0]
    plt.title("Consumo in "+ Paese + " di Energia Primaria per fonti")
    plt.legend(loc='lower left')
    plt.xlabel("anno")
    plt.ylabel("Energia (TWh)")
    plt.grid(which="both")
    plt.show()
    
#-----------------FONTI PER LA PRODUZIONE DI ENERGIA ELETTRICA----
ShareElectricityBySourceWorld = pd.read_csv('Share of electricity production by sourceWorld.csv')

Years=ShareElectricityBySourceWorld["Year"].values
OtherRenewables=ShareElectricityBySourceWorld["OtherRenewables"].values
Bioenergy=ShareElectricityBySourceWorld["Bioenergy"].values
Solar=ShareElectricityBySourceWorld["Solar"].values
Wind=ShareElectricityBySourceWorld["Wind"].values
Hydropower=ShareElectricityBySourceWorld["Hydropower"].values
Nuclear=ShareElectricityBySourceWorld["Nuclear"].values
Gas=ShareElectricityBySourceWorld["Gas"].values
Oil=ShareElectricityBySourceWorld["Oil"].values
Coal=ShareElectricityBySourceWorld["Coal"].values

plt.plot(Years,OtherRenewables,label="Other Renewables")
plt.plot(Years,Bioenergy,label="Bioenergy")
plt.plot(Years,Solar,label="Solar")
plt.plot(Years,Wind,label="Wind")
plt.plot(Years,Hydropower,label="Hydropower")
plt.plot(Years,Nuclear,label="Nuclear")
plt.plot(Years,Gas,label="Gas")
plt.plot(Years,Oil,label="Oil")
plt.plot(Years,Coal,label="Coal")

plt.title("Produzione mondiale di Energia Elettrica per fonti")
plt.legend(loc='lower left')
plt.xlabel("anno")
plt.ylabel("Energia (TWh)")
plt.grid(which="both")
plt.show()

OtherRenewables[OtherRenewables <= 0] = np.nan
plt.semilogy(Years,OtherRenewables,label="Other Renewables")
Bioenergy[Bioenergy < 1e-10] = np.nan
plt.semilogy(Years,Bioenergy,label="Bioenergy")
Solar[Solar < 1e-10] = np.nan
plt.semilogy(Years,Solar,label="Solar")
Wind[Wind < 1e-10] = np.nan
plt.semilogy(Years,Wind,label="Wind")
Hydropower[Hydropower < 1e-10] = np.nan
plt.semilogy(Years,Hydropower,label="Hydropower")
Nuclear[Nuclear < 1e-10] = np.nan
plt.semilogy(Years,Nuclear,label="Nuclear")
Gas[Gas < 1e-10] = np.nan
plt.semilogy(Years,Gas,label="Gas")
Oil[Oil < 1e-10] = np.nan
plt.semilogy(Years,Oil,label="Oil")
Coal[Coal < 1e-10] = np.nan
plt.semilogy(Years,Coal,label="Coal")

plt.title("Produzione mondiale di Energia Elettrica per fonti")
plt.legend(loc='lower left')
plt.xlabel("anno")
plt.ylabel("Energia (TWh)")
plt.grid(which="both")
plt.show()
