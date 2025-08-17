from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from mt103 import MT103

# Optional: register a monospaced font for SWIFT-like look
pdfmetrics.registerFont(TTFont('CourierNew', 'cour.ttf'))  # Make sure you have cour.ttf in folder or skip this line

def mt103_to_pdf(mt103_obj, filename="mt103_swift.pdf"):
    c = canvas.Canvas(filename, pagesize=A4)
    c.setFont("Courier", 10)  # Monospaced font like SWIFT printouts

    y = 280 * mm

    # Block 1
    c.drawString(20 * mm, y, f"{{1:{mt103_obj.basic_header}}}")
    y -= 6 * mm
    # Block 2
    c.drawString(20 * mm, y, f"{{2:{mt103_obj.application_header}}}")
    y -= 6 * mm
    # Block 3
    if mt103_obj.user_header:
        c.drawString(20 * mm, y, f"{{3:{mt103_obj.user_header.raw}}}")
        y -= 6 * mm
    # Block 4 (fields)
    c.drawString(20 * mm, y, "{4:")
    y -= 6 * mm
    if mt103_obj.text:
        t = mt103_obj.text
        c.drawString(25 * mm, y, f":20:{t.transaction_reference}"); y -= 6 * mm
        c.drawString(25 * mm, y, f":23B:{t.bank_operation_code}"); y -= 6 * mm
        c.drawString(25 * mm, y, f":32A:{t.date.strftime('%y%m%d')}{t.interbank_settled_currency}{t.interbank_settled_amount}"); y -= 6 * mm
        c.drawString(25 * mm, y, f":33B:{t.original_ordered_currency}{t.original_ordered_amount}"); y -= 6 * mm
        c.drawString(25 * mm, y, f":50K:{t.ordering_customer}"); y -= 6 * mm
        if t.ordering_institution:
            c.drawString(25 * mm, y, f":52A:{t.ordering_institution}"); y -= 6 * mm
        if t.sender_correspondent:
            c.drawString(25 * mm, y, f":53B:{t.sender_correspondent}"); y -= 6 * mm
        if t.account_with_institution:
            c.drawString(25 * mm, y, f":57C:{t.account_with_institution}"); y -= 6 * mm
        c.drawString(25 * mm, y, f":59:{t.beneficiary}"); y -= 6 * mm
        if t.remittance_information:
            c.drawString(25 * mm, y, f":70:{t.remittance_information}"); y -= 6 * mm
        c.drawString(25 * mm, y, f":71A:{t.details_of_charges}"); y -= 6 * mm
        if t.sender_to_receiver_information:
            c.drawString(25 * mm, y, f":72:{t.sender_to_receiver_information}"); y -= 6 * mm
    c.drawString(20 * mm, y, "-}")
    y -= 6 * mm

    # Block 5
    if mt103_obj.trailer:
        c.drawString(20 * mm, y, f"{{5:{mt103_obj.trailer}}}")

    c.showPage()
    c.save()
    print(f"PDF saved to {filename}")


if __name__ == "__main__":
    # Example from your tests
    MESSAGE1 = "{1:F01ASDFJK20AXXX0987654321}{2:I103ASDFJK22XXXXN}{4: :20:20180101-ABCDEF :23B:GHIJ :32A:180117CAD5432,1 :33B:EUR9999,0 :50K:/123456-75901 SOMEWHERE New York 999999 GR :53B:/20100213012345 :57C://SC200123 :59:/201001020 First Name Last Name a12345bc6d789ef01a23 Nowhere NL :70:test reference test reason payment group: 1234567-ABCDEF :71A:SHA :77B:Test this -}"

    mt103_obj = MT103(MESSAGE1)
    mt103_to_pdf(mt103_obj)
