# -*- coding: utf-8 -*-
"""
Created on Sun Sep 11 10:57:16 2022

@author: stars
"""
import numpy as np

class Location ():
    def __init__(self,latitude):
        self.degree = latitude[0]
        self.min = latitude[1]
        self.sec = latitude[2]
        self.direction = latitude[3]
   
    def latitude_angle (self):
        self.latitude_angle = np.deg2rad(self.degree+(self.min/60)+(self.sec/3600))
        if self.direction=="S":
          sign = -1 
        else: 
            sign = 1
        return  sign * self.latitude_angle
    

class Time():
    def __init__ (self,hour,day):
        self.hour = hour
        self.day = day
    
    def hour_angle (self):
        self.hour_angle = np.deg2rad((360/24)*(self.hour-12))
        return self.hour_angle
   
    def solar_declination_angle (self):
        self.solar_declination_angle =np.deg2rad(-23.44*np.cos(np.deg2rad((360/365)*(self.day+10))))
        return  self.solar_declination_angle

##########################################################################
def zenith_and_azimuth_angle (location,time):
    
    solar_declination_angle = time.solar_declination_angle()
    latitude_angle = location.latitude_angle()
    hour_angle = time.hour_angle ()

##zenith_angle###
    cos_zenith_angle = ((np.sin(solar_declination_angle))*(np.sin(latitude_angle)))+((np.cos(solar_declination_angle))*(np.cos(latitude_angle))*(np.cos(hour_angle))) 
    zenith_angle = np.rad2deg(np.arccos(cos_zenith_angle))
    

    
##azimuth_angle###  
    tan_azimuth_angle = np.sin(hour_angle) / ((np.sin(latitude_angle)*np.cos(hour_angle)) - (np.cos(latitude_angle)*np.tan(solar_declination_angle)))
    if np.sin(hour_angle)>=0:
        if tan_azimuth_angle >=0:
           azimuth_angle = 180 + np.rad2deg(np.arctan(tan_azimuth_angle))
        else:
            azimuth_angle = 360 + np.rad2deg(np.arctan(tan_azimuth_angle))
    if np.sin(hour_angle) < 0:  
        if tan_azimuth_angle > 0:
          azimuth_angle = np.rad2deg(np.arctan(tan_azimuth_angle))
        else:
          azimuth_angle = 180 + np.rad2deg(np.arctan(tan_azimuth_angle))
   
    return  zenith_angle , azimuth_angle

#########
latitude=35,44,0,"N" #latitude of Tehran (degree,min,sec,direction)
City = Location(latitude) #Longitude can also be added if the code is developed.
time1 = Time(14,1) # hour (0 to 24) and the day (0 to 365)

print ("zenith_angle and azimuth_angle = ",zenith_and_azimuth_angle(City,time1) )