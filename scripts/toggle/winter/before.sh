# two CC0 window photographs (SOURCES.md), fetched and checked, become the frost map ice.bin
U=https://pd12m.s3.us-west-2.amazonaws.com/images
curl -fsSL --retry 5 -o photo-21.jpg $U/5e1198f5-bb2f-55c3-87fe-7534fbb42985.jpeg
curl -fsSL --retry 5 -o photo-47.jpg $U/c3f791c2-8694-538c-a59d-579c41121a5a.jpeg
echo "8614f5d383a18ed97f1c5366877bdbc907f0fdad2627442bbbcf604fec0634e1  photo-21.jpg
c48531d9c1bf276c3c9afc2e7a4eb361db8c75f7dd4246643243e770c6d64585  photo-47.jpg" | sha256sum -c -
python3 comp.py
