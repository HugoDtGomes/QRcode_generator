import qrcode


class MyQR:
    def __init__(self, size:int, padding: int):
        self.qr = qrcode.QRCode(box_size=size, border= padding)
    
    def create_qr(self, file_name: str, fg: str, bg: str):
        # user_input: str =input('enter text:')
        user_input = 'www.google.com'
        try:
            self.qr.add_data(user_input)
            qr_image = self.qr.make_image(fill_color = fg, back_color = bg)
            qr_image.save(file_name)
        
        except Exception as e:
            print(f'Error: {e}')


def main():
    myqr = MyQR(size=10,padding=4)
    myqr.create_qr('sample.png',
                    fg ='black',
                    bg ='cyan')


if __name__ =='__main__':
    main()