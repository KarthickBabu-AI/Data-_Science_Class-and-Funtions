class qualQuan1():
    def qualQuan(dataset):
        qual=[]
        quan=[]
        for columnnames in dataset.columns:
            if dataset[columnnames].dtype=="object":
                #print("This is Object")
                qual.append(columnnames)
            else:
                #print("This is not an Object")
                quan.append(columnnames)
        return qual,quan
    def freQ (columnName,dataset):
        freqT=pd.DataFrame(columns=["UniqueValue","Freq","Relative Freq","Cusum"])
        freqT["UniqueValue"]=dataset[columnName].value_counts().index
        freqT["Freq"]=dataset[columnName].value_counts().values
        freqT["Relative Freq"]=(freqT["Freq"]/dataset[columnName].count())
        freqT["Cusum"]=freqT["Relative Freq"].cumsum()
        return freqT
    def Univariate(dataset,quan):
        table=pd.DataFrame(index=    "Mean","Median","Mode","Q1:25%","Q2:50%","Q3:75%","99","Q4:100%","IQR","1.5RULE","Lesser","Higher","Max","min"],columns=quan)
        for col in quan:
            table[col]["Mean"]=float(dataset[col].mean())# start with column and row
            table[col]["Median"]=float(dataset[col].median())# start with column and row
            table[col]["Mode"]=float(dataset[col].mode()[0])# start with column and row
            table[col]["Q1:25%"]=float(dataset.describe()[col]["25%"])# start with column and row
            table[col]["Q2:50%"]=float(dataset.describe()[col]["50%"])# start with column and row
            table[col]["Q3:75%"]=float(dataset.describe()[col]["75%"])# start with column and row % should be same as dataset. describe
            table[col]["99"]=float(np.percentile(dataset[col],99))#in case required different % than the dataset.describe
            table[col]["Q4:100%"]=float(dataset.describe()[col]["max"])# start with column and row
            table[col]["Q4:100%"]=float(dataset.describe()[col]["max"])# start with column and row
            table[col]["IQR"]=float(table[col]["Q3:75%"]-table[col]["Q1:25%"]) #IQR calculations
            table[col]["1.5RULE"]=float(1.5*table[col]["IQR"])# 1.15 rule formula
            table[col]["Lesser"]=float(table[col]["Q1:25%"]-table[col]["1.5RULE"])# How to find lesser IQR
            table[col]["Higher"]=float(table[col]["Q3:75%"]+table[col]["1.5RULE"])# How to find Higher IQR
            table[col]["Max"]=float(dataset[col].max())# To find entire dataset max value for the quan
            table[col]["min"]=float(dataset[col].min())# To find entire dataset minimum value for the quan
        return table
    def outlier(quan):
        Lesser=[]
        Higher=[]
        for col in quan:
            if(table[col]["min"]<table[col]["Lesser"]):
                Lesser.append(col)
            if(table[col]["Max"]>table[col]["Higher"]):
                Higher.append(col)
        return Lesser,Higher
    def replacing_outlier(quan):
        Lesser=[]
        Higher=[]
        for col in quan:
            if(table[col]["min"]<table[col]["Lesser"]):
                Lesser.append(col)
            if(table[col]["Max"]>table[col]["Higher"]):
                Higher.append(col)
        return Lesser,Higher