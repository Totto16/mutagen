from pathlib import Path

import mutagen


dest = "/home/totto/Code/mutagen/file_example_MP4_480_1_5MG.mp4"

with Path("/home/totto/Code/video_lang_detect/tests/files/cache/file_example_MP4_480_1_5MG.mp4").open("rb") as f:
    data = f.read(-1)
    
    with Path(dest).open("rb+") as f2:
        f2.truncate(0)
        f2.write(data)
        
    

handle = mutagen.File(dest)

handle[ '\xa9cmt'] = "Test comment 1"
handle['----:lt.totto:video_language_detect_uuid:file_uuid']  = b"TEST FREEFORM"

handle.save()

handl2 = mutagen.File(dest)

handl2[ '\xa9cmt'] = "Test comment 2"

handl2.save()
