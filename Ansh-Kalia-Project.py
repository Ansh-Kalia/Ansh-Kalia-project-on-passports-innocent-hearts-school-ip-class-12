# -*- coding: utf-8 -*-
"""
Created on Fri Aug 28 19:45:12 2026

@author: ansh
"""

import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame()
csv_file ="C:\\Users\\ansh\\Downloads\\ppsv1.csv"
csv1 = "C:\\Users\\ansh\\Downloads\\ppsv1.csv"

def introduction():
    msg="""
            Passport is one of the most basic requirement if you want to travel outside of
            India. In order to
            support the needs of passport of its citizen, Government of India has established
            regional passport
            offices across the India in different cities.

            In this project we are going to analyse the same dataset using Python Pandas on
            windows machine but the
            project can be run on any machine that supports Python and Pandas. Besides pandas
            we also used matplotlib python
            module for visualization of this dataset.

            The whole project is divided into four major parts ie reading, analysis,
            visualization and export. all these
            parts are further divided into menus for easy navigation

            NOTE: Python is case-SENSITIVE so type exact Column Name wherever required.

            \n\n\n"""
    for x in msg:
        print(x,end ='')
    wait = input('Press any key to continue.....')


df =pd.read_csv(csv_file)

def data_analysis_menu():
    df = pd.read_csv(csv_file)
    while True:
        print('\n\nData Analysis MENU ')
        print('_'*50)
        print('1.  Show Whole DataFrame\n')
        print('2.  Show Columns\n')
        print('3.  Show Top Rows\n')
        print('4.  Show Bottom Rows\n')
        print('5.  Add a New Record\n')
        print('6.  Add a New Column\n')
        print('7.  Delete a Column\n')
        print('8.  Delete a Record\n')
        print('9.  Exit (Move to main menu)\n')
        ch = int(input('Enter your choice:'))

        if ch == 1:
            print(df)
            wait = input('Press any key to continue.....')

        if ch == 2:
            print(df.columns)
            wait = input('Press any key to continue.....')

        if ch == 3:
            n = int(input('Enter Total rows you want to show :'))
            print(df.head(n))
            wait = input('Press any key to continue.....')

        if ch == 4:
            n = int(input('Enter Total rows you want to show :'))
            print(df.tail(n))
            wait = input('Press any key to continue.....')

        if ch==5:
            a = input('Enter service Name :')
            b = input('Enter New Rpo Name :')
            c = input(' Enter New Scheme Type :')
            d = int(input('Enter Total LastWeekCount :'))
            e = int(input('Enter LastMonthCount :'))
            f = int(input('Enter YearTillDate :'))
            g = input('Enter Date of Entry :')
            data = {'ServiceName': a,'RpoName': b ,'SchemeType': c,'LastWeekCount': d,'LastMonthCount': e,'YearTillDate': f,'Date': g}
            df = pd.concat([df, pd.DataFrame([data])], ignore_index=True)
            print(df)
            wait = input('Press any key to continue.....')

        if ch==6:
            col_name = input('Enter new column name :')
            col_value = int(input('Enter default column value :'))
            df[col_name]=col_value
            print(df)
            print('\n\n\n Press any key to continue....')
            wait=input()

        if ch==7:
            col_name =input('Enter column Name to delete :')
            del df[col_name]
            print(df)
            print('\n\n\n Press any key to continue....')
            wait=input()
        if ch==8:
            index_no =int(input('Enter the Index Number that You want to delete :'))
            df = df.drop(df.index[index_no])
            print(df)
            print('\n\n\n Press any key to continue....')
            wait = input()

        if ch == 9:
            break


def graph():
    df = pd.read_csv(csv_file)
    while True:
        print('\nGRAPH MENU ')
        print('_'*100)
        print('1.  Year till date LINE Graph\n')
        print('2.  Year till date Bar Graph\n')
        print('3.  Last week count line graph\n')
        print('4.  Last week count bar graph\n')
        print('5.  Last Month Count line graph\n')
        print('6.  Last Month Count bar graph\n')
        print('7.  All Records line graph\n')
        print('8.  Exit (Move to main menu)\n')
        ch = int(input('Enter your choice: '))

        if ch==1:
            x = df['RpoName']
            y = df['YearTillDate']
            plt.xticks(rotation='vertical')
            plt.xlabel('Regional Offices')
            plt.ylabel('Total Passport served')
            plt.title('Passport served')
            plt.grid(True)
            plt.plot(x, y,'r')
            plt.show()

        if ch==2:
            x = df['RpoName']
            y = df['YearTillDate']
            plt.xticks(rotation='vertical')
            plt.xlabel('Regional Offices')
            plt.ylabel('Total Passport served')
            plt.title('Passport served')
            plt.bar(x, y,color = 'orange')
            plt.grid(True)
            plt.show()

        if ch==3:
            x = df['RpoName']
            y = df['LastWeekCount']
            plt.xticks(rotation='vertical')
            plt.xlabel('Regional Offices')
            plt.ylabel('Total Passport served')
            plt.title('Passport served')
            plt.grid(True)
            plt.plot(x, y,'c')
            plt.show()

        if ch==4:
            x = df['RpoName']
            y = df['LastWeekCount']
            plt.xticks(rotation='vertical')
            plt.xlabel('Regional Offices')
            plt.ylabel('Total Passport served')
            plt.title('Passport served')
            plt.grid(True)
            plt.bar(x, y,color = 'red')
            plt.show()

        if ch==5:
            x = df['RpoName']
            y = df['LastMonthCount']
            plt.xticks(rotation='vertical')
            plt.xlabel('Regional Offices')
            plt.ylabel('Total Passport served')
            plt.title('Passport served')
            plt.grid(True)
            plt.plot(x, y,'k')
            plt.show()

        if ch==6:
            x = df['RpoName']
            y = df['LastMonthCount']
            plt.xticks(rotation='vertical')
            plt.xlabel('Regional Offices')
            plt.ylabel('Total Passport served')
            plt.title('Passport served')
            plt.grid(True)
            plt.bar(x, y,color = 'green')
            plt.show()

        if ch==7:
            x = df['RpoName']
            y1 = df['LastWeekCount']
            y2 = df['LastMonthCount']
            y3 = df['YearTillDate']
            plt.xticks(rotation='vertical')
            plt.xlabel('Regional Offices')
            plt.ylabel('Total Passport served')
            plt.title('Passport served')
            plt.grid(True)
            plt.plot(x, y1,'r', label = 'Last Week Count')
            plt.plot(x, y2,'m', label = 'Last Month Count')
            plt.plot(x, y3,'g', label = 'Year Till Date')
            plt.legend()
            plt.show()

        if ch==8:
            break


def export_menu():
    df = pd.read_csv(csv_file)
    while True:
        print('\n\nEXPORT MENU ')
        print('_'*50)
        print('1.  CSV File\n')
        print('2.  Exit (Move to main menu)')
        ch = int(input('Enter your Choice : '))

        if ch==1:
            df.to_csv(csv1, index=False)
            print("\n\nCheck your new file in the same location as original file.... ")
            wait = input('press any key to continue')

        if ch == 2:
            break


def main_menu():
    introduction()
    while True:
        print('MAIN MENU ')
        print('_'*50)
        print('1.  Data Analysis Menu\n')
        print('2.  Graph Menu\n')
        print('3.  Export Data\n')
        print('4.  Exit\n')
        choice = int(input('Enter your choice :'))

        if choice==1:
            data_analysis_menu()

        if choice==2:
            graph()

        if choice==3:
            export_menu()

        if choice==4:
            break


main_menu()