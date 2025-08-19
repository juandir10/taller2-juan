#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Nov 20 09:17:14 2021

@author: juandiegor
"""
matriz=[[3,1,3],[4,10,6],[-1,100,9]]

def calcular_promedio(matriz:list)->float:
    suma=0
    contador=0
    i=0
    tam=len(matriz)
    while i < tam:
        j=0
        tam2=len(matriz[i])
        while j < tam2:
            actual=matriz[i]
            if actual[j]>=0:
                suma+=actual[j]
                contador+=1
            j+=1
        i+=1
    promedio_final=round(suma/contador,2) 
    return promedio_final
print(calcular_promedio(matriz))

def calcular_promedio_fila(matriz:list, fila:int)->float:
    suma=0
    contador=0
    i=0
    tam=len(matriz[fila])
    while i < tam:
        actual=matriz[fila]
        suma+=actual[i]
        contador+=1
        i+=1
    promedio_fila=suma/contador 
    rta=round(promedio_fila,2)
    return rta
print(calcular_promedio_fila(matriz, 2))

def hay_100(matriz:list)->bool:
    i=0
    longitud_matriz=len(matriz)
    encontro=False
    while i < longitud_matriz and not(encontro):
        j=0
        columnas=len(matriz[i])
        while j < columnas and not(encontro):
            actual=matriz[i][j]
            if actual==100:
                encontro=True
            j+=1
        i+=1
        
    return encontro 
print(hay_100(matriz))

def calcular_la_diagonal(matriz:list)->float:
    contador=0
    suma=0
    i=0
    tam_matriz=len(matriz)
    j=0
    f=0
    while i < tam_matriz:
        num_columnas=len(matriz[i])
        while j < num_columnas and contador==f:
            actual=matriz[i][j]
            if actual!=0:
                suma+=actual
                contador+=1
        j+=1
        f+=1
        i+=1
    promedio_editado=round(suma/contador,2)
    return promedio_editado
print(calcular_la_diagonal(matriz))


def fila_de_valores_en_0(matriz:list)->bool:
    i=0
    tam_matriz=len(matriz)
    todos_son_0=False
    suma=0
    contador=0
    while i < tam_matriz and not(todos_son_0):
        j=0
        columnas=len(matriz[i])
        while j < columnas and not(todos_son_0):
            actual=matriz[i]
            suma+=actual[j]
            contador+=1
            j+=1
        if suma/contador==0:
            todos_son_0_final=True
        i+=1
    return todos_son_0_final

print(fila_de_valores_en_0(matriz))

print('Linea nueva para Taller 2')

print('Nueva linea de código para la parte de branch')

print('Cambio despues de publicar en github')


def saludo():
    return "hola, estoy cambiando tu archivo att majitoo"

print(saludo())


