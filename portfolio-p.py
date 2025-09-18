
import pandas as pd

dados = {
    'animais': ['Leão', 'Macaco', 'Cobra', 'Largato', 'Papagaio', 'Arara'],
    'quantidade': ['4', '6', '8', '2', '4', '24'],
    'setor': ['Mamiferos', 'Mamiferos', 'Repteis', 'Repteis', 'Aves', 'Aves']
}
df = pd.DataFrame(dados)
print(df)

import matplotlib.pyplot as plt

plt.figure(figsize=(8,5))
plt.bar(df['animais'], df['quantidade'], color='green')
plt.title('Quantidade de Animais por especies')
plt.xlabel('animais')
plt.ylabel('quantidade')
plt.show()

import plotly.express as px

fig = px.pie(df, names='setor', values='quantidade',title='Distribuição por setor')
fig.show()

import seaborn as sns
import matplotlib.pyplot as plt

plt.figure(figsize=(8,5))
sns.barplot(data=df, x="setor", y="quantidade", estimator=sum, ci=None)
plt.title('Quantidade Total de Animais por setor')
plt.show()
