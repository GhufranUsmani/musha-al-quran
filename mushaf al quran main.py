import streamlit as st
import requests


st.title("Mus AL  Quran ")

surahName= requests.get("https://api.alquran.cloud/v1/surah").json()["data"]
surahNameList=[f"{s["number"]}.{s["name"]} {s["englishName"]}"  for s in surahName]
SurahNumber=  st.selector("choose a surah",surahNameList)


surahNumber=SurahNumber.split(".")[0]



surah= requests.get(f"https://api.alquran.cloud/v1/surah/{surahNumber}/ar.abdurrahmaansudais").json()["data"]["ayahs"]



for a in surah:
    st.success(a["numberInSurah"])
    st.info(a["text"])
    st.audio(a["audio"])





