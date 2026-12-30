#!/bin/sh
folder=/usr/share/protontank
exec java -cp "${folder}/protontank.jar:${folder}/core.jar" protontank "$@"
