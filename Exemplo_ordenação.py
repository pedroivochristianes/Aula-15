import pandas as pd 

df = pd.read_excel("Vendas_empresas.xlsx")

#print(df.sort_values("Salario")) #ordena de forma crescente, a coluna posta ali. Nesse caso Salario

#df.sort_values("Salario", ascending=False, inplace=True)  #ascendente como falso. Ai ordena de forma decrescente. Para ter mudança precisa colocar inplace = true 

#df.sort_values(["Salario", "Vendas_Mes"]) # precisa ter o implace = true 
#print(df.sort_values(["Salario", "Vendas_Mes"]))

df2 = df[["Salario", "Vendas_Mes"]]

""" pd.concat([df, df2])

print(pd.concat([df, df2]))   """# concatena os dois dataframes de forma vertical 

#pd.concat([df, df2], axis=1) # comando sem inplace=True não altera o dataframe
 
# pd.merge(df, df2, on="Vendas_Mes") # faz a junção não a concatenação . como as duas tem salário, fica salário x e salário y. Vendas_Mes permaneceu apenas um, pois era a coluna chave.

print(pd.merge(df, df2, on="Vendas_Mes")) 


