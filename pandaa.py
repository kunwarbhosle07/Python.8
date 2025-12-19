import pandas as pd

data={'Name': ['A', 'B', 'C'], 'Age': [20, 25, 30]}
df=pd.DataFrame(data)
print(df)

s=pd.Series([10,20,30,40])          #while printing it will also show the data type i.e. int64
print(s)
print(s[2])

data={
    'Name': ['Tom','Jerry', 'Spike'],
    'Marks':[85, 75, 90]
}
df=pd.DataFrame(data)
print(df)
print(df['Name'])
print(df['Marks'])

df=pd.DataFrame({'A':[1,2,3],
                 'B':[4,5,6],
                 'C':[7,8,9]})

print(df['A'])          #Select collumn
print(df.loc[1])        #Select rows by index label
print(df.iloc[0:2])     #Select rows by integer position ==> (first 2 rows for this one)
print(df[df['B']>4])    #Conditional selection

df=pd.DataFrame({'A':[1,2,3],
                 'B':[4,5,6],
                 'C':[7,8,9]})

df['D']=df['A']+df['B']     #add a new collumn
df['E']=df['B']+df['C']
print(df)

df.loc[1,'A']=100           #update a value
print(df)

df=df.drop('C', axis=1)     #deletes a collumn
print(df)
df=df.drop(2, axis=0)       #deletes a row
print(df)

df=pd.DataFrame({'A':[1,2,3],
                 'B':[4,5,6],
                 'C':[7,8,9]})

df = df.rename(columns={'A':'Alpha'})
print(df)

df=pd.DataFrame({
    'Name':['A','B','C','D'],
    'Age':[25,30,35,45]
})

print(df[df['Age']<30])

print(df[(df['Age']>25) & (df['Age']<40)])

df=pd.DataFrame({
    'Name':['A','B','C'],
    'Marks':[88, 75, 92]
})
print(df.sort_values('Marks'))
print(df.sort_values('Marks', ascending=False))

df=pd.DataFrame({'Team':['A','A','B','B'],
                 'Score':[10,20,30,40]})

print(df.groupby('Team').sum())

df1=pd.DataFrame({'A':[1,2,3]}, index=('x','y','z'))
df2=pd.DataFrame({'B':[4,5,6]}, index=('x','y','z'))

print(df1.join(df2))

df1=pd.DataFrame({'A':[1,2,3]})
df2=pd.DataFrame({'A':[4,5,6]})

print(pd.concat([df1,df2]))            #concats in a single collumn
print(pd.concat([df1,df2] ,axis=1))    #make 2 seperate collumns

df=pd.DataFrame({
    'Date': ['2025-01-02', '2025-02-15', '2025-03-10']
})

df['Date']=pd.to_datetime(df['Date'])

print(df['Date'].dt.month)
print(df['Date'].dt.day)

print(df[df['Date'] > '2025-02-01'])

