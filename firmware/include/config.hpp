#pragma once
#include "logic.hpp"
#include <stddef.h>
struct Broker {
 char host[96]=""; uint16_t port=1883;
 char user[64]="", pass[96]="", ca[2048]="";
 bool tls=false, insecure=false;
};
struct Config {
 uint32_t magic=0x57430202;
 wc::Settings settings;
 char ssid[33]="", wifiPass[65]="", serial[40]="";
 char report[128]="bambu/p1s/report", request[128]="bambu/p1s/request", prefix[96]="zolee/wastecollector";
 char webUser[48]="", webPass[96]="";
 bool english=false, extraBroker=false, remote=true;
 Broker printer, telemetry;
};
