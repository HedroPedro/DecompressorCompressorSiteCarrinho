import gzip
import re
from functools import reduce

if __name__ == '__main__':
    #with open('a.txt') as file:
    #    with open('result.html', 'wb') as write:
    #        hex_pattern = r'0x[0-9A-Fa-f]{2}'
    #        hex_matches = re.findall(hex_pattern, file.read())
    #        # Convert hex strings to integers
    #        byte_values = bytes([int(hex_val, 16) for hex_val in hex_matches])
    #        print(len(byte_values))
    #        bytes = gzip.decompress(byte_values)
    #        print(len(bytes))
    #        write.write(bytes)

    with open('index_ov2640.html', 'rb') as file:
        with open('camera_pins.h', 'w') as write:
            byte = file.read()
            byte = gzip.compress(byte)

            write.write('#ifndef CAMERA_PINS_H_\n')
            write.write('#define CAMERA_PINS_H_\n')
            write.write(f'#define index_ov2640_html_gz_len {len(byte)}\n')
            write.write('const unsigned char index_ov2640_html_gz[] = {\n')
            for i in range(0, len(byte), 20):
                chunk = byte[i:i+20]
                hex_values = ','.join(hex(b) for b in chunk)

                # Add comma after line if it's not the last chunk
                if i + 20 < len(byte):
                    write.write(f"  {hex_values},\n")
                else:
                    write.write(f"  {hex_values}\n")
            write.write('};\n')
            write.write('#endif\n')
        