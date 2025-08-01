import configparser

config = configparser.RawConfigParser()
config.read("E:\\Automation_July\\july\\CredKart\\Configuration\\config.ini")


class Readconfig():

    @staticmethod
    def geturl():
        url = config.get('common file', 'URL')
        return url

    @staticmethod
    def getemail():
        email = config.get('common file', 'email')
        return email

    @staticmethod
    def getpassword():
        password = config.get('common file', 'password')
        return password
