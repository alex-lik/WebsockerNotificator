#!/bin/bash
port=5000
pids=$(lsof -ti:$port) # | xargs kill
kill -9 $pids









