# STARTUP INVESTMENT FRAMEWORK
## Khung mô hình hóa tiềm năng startup từ vị trí nhà đầu tư

**Phiên bản:** V0.1 — Conceptual Map / Research Handoff  
**Tác giả ý tưởng:** Kevin T.N.  
**Mục đích:** Bàn giao cho Codex để tiếp tục phân rã, mô hình hóa, thiết kế phép đo và triển khai thử nghiệm.  
**Trạng thái:** Bản đồ sơ khai, chưa hiệu chỉnh bằng dữ liệu thực tế, chưa có trọng số hoặc công thức chấm điểm tổng hợp đã được xác lập.

---

## 1. Điểm xuất phát và phạm vi

Đứng ở vị trí nhà đầu tư: ta có một lượng nguồn lực nhất định trong tay và muốn sử dụng nguồn lực ấy để hỗ trợ một quá trình tạo ra giá trị, với kỳ vọng nhận lại một phần thành quả trong tương lai.

Mục tiêu dài hạn của dự án là xây dựng một framework căn bản để các quỹ đầu tư khảo sát tiềm năng của một ý tưởng khởi nghiệp, khả năng hiện thực hóa ý tưởng, khả năng duy trì và mở rộng hệ thống, cũng như khả năng thu hồi giá trị của nhà đầu tư.

Không bắt đầu bằng việc lấy một scorecard VC có sẵn rồi thay đổi vài trọng số. Trước hết dựng mô hình từ các quan hệ căn bản, sau đó mới đối chiếu với các phương pháp hiện có. Việc tái dựng không hàm ý phương pháp này mới về mặt học thuật hoặc tốt hơn các phương pháp đã tồn tại.

Ba đối tượng cần phân biệt:

- **Idea:** tổ hợp ý tưởng và thành phần sản phẩm.
- **Founder / Team:** chủ thể hiện thực hóa ý tưởng.
- **System:** hệ thống chuyển hóa, phân phối và thu hồi giá trị.

Ba tầng tiềm năng cần khảo sát riêng:

1. **Tiềm năng của mầm:** tổ hợp ý tưởng có khả năng tạo ra giá trị gì, trong điều kiện nào?
2. **Tiềm năng sinh trưởng:** với người triển khai, nguồn lực và môi trường cụ thể, hệ thống có thể hình thành, duy trì và mở rộng đến đâu?
3. **Tiềm năng thu hoạch:** với cơ chế góp vốn và phân chia lợi ích cụ thể, nhà đầu tư có thể thu hồi giá trị gì, khi nào, với mức bất định nào?

Một ý tưởng tốt không mặc nhiên là một startup khả thi. Một startup khả thi không mặc nhiên là một khoản đầu tư tốt.

## 2. Hình ảnh ẩn dụ: nhà đầu tư và người trồng cây

### 2.1. Thiết lập hệ quy chiếu gốc

Hãy hình dung nhà đầu tư có nguồn lực và tìm một người đang trồng cây. Nhà đầu tư cung cấp phân bón, công cụ hoặc những nguồn lực khác để người đó trồng cây. Khi cây ra quả, hai bên chia sẻ thành quả theo cơ chế đã thỏa thuận.

```mermaid
flowchart LR
    I[Nhà đầu tư] -->|Cung cấp nguồn lực| F[Người trồng]
    S[Mầm cây] --> P[Quá trình sinh trưởng]
    F --> P
    E[Môi trường] --> P
    P --> O[Quả / Thành quả]
    O -->|Phân chia theo thỏa thuận| I
    O --> F
```

Điều cần giữ là bản chất của quan hệ: **đưa nguồn lực hiện tại vào một quá trình sinh trưởng nhằm thu hồi một phần giá trị trong tương lai.**

### 2.2. Phương pháp phát triển mô hình bằng ẩn dụ

Ẩn dụ không chỉ dùng để minh họa một mô hình đã có. Nó là công cụ tạo câu hỏi và phát hiện biến số.

Quy trình:

1. Xác lập hệ quy chiếu đích: nhà đầu tư, startup và quá trình tạo ra giá trị.
2. Chọn hệ quy chiếu ẩn dụ: trồng cây, chăm sóc, thu hoạch và nhân giống.
3. Tạm thời đứng hoàn toàn trong hệ quy chiếu ẩn dụ. Chưa vội dùng thuật ngữ tài chính hay startup.
4. Đặt câu hỏi: đối tượng này tồn tại thế nào? Cấu tạo từ gì? Cần gì để hình thành và duy trì? Tương tác với cái gì? Điều kiện nào tạo ra hệ quả nào? Thay đổi một thành phần thì chuyện gì xảy ra?
5. Phân rã các đối tượng, hành động, nguồn lực, điều kiện, trạng thái, hệ quả và quan hệ trong hệ ẩn dụ.
6. Mapping ngược từng thành phần hoặc quan hệ sang hệ startup. Xác định thành phần tương ứng, phạm vi tương đồng và phần không tương đồng.
7. Nếu có quan hệ khả dĩ trong hệ đích, bổ sung nó như một giả thuyết cần kiểm chứng; nếu không có tương ứng hữu ích thì bỏ qua, không ép mapping.
8. Thiết kế phép đo hoặc thí nghiệm để khảo sát quan hệ trong thực tại, cập nhật lại mô hình.
9. Lặp lại ở tầng sâu hơn: mỗi thành phần vừa tìm ra có thể tiếp tục được phân rã như một hệ thống riêng.

```mermaid
flowchart TD
    A[Hệ đích: đầu tư startup] --> B[Hệ ẩn dụ: trồng cây]
    B --> C[Đặt câu hỏi về sự tồn tại và sinh trưởng]
    C --> D[Phân rã đối tượng và thiết lập quan hệ]
    D --> E[Mapping ngược sang hệ đích]
    E --> F{Có tương ứng hợp lý?}
    F -->|Có| G[Giả thuyết / Biến số mới]
    F -->|Không| H[Loại bỏ hoặc điều chỉnh ẩn dụ]
    G --> J[Thiết kế phép đo và kiểm chứng]
    J --> K[Cập nhật bản đồ]
    K --> C
    H --> C
```

**Nguyên tắc:** không lấy tính đúng của một quan hệ trong hệ ẩn dụ làm bằng chứng rằng quan hệ tương ứng chắc chắn đúng trong hệ đích. Cần kiểm tra cả khả năng tương ứng về cơ chế, không chỉ sự giống nhau về ngôn ngữ.

### 2.3. Bản đồ câu hỏi và mapping ngược

| Câu hỏi trong hệ trồng cây | Mapping sang startup | Dữ liệu / biến số có thể khảo sát |
|---|---|---|
| Mầm cây là giống gì, được lai từ những giống nào? | Tổ hợp ý tưởng, sản phẩm gốc | Thành phần, tính năng, cấu trúc tổ hợp |
| Đặc tính nào được giữ lại, đặc tính nào mới? | Hằng và biến trong thị trường tại thời điểm khảo sát | Baseline, biến khác biệt, giá trị gia tăng |
| Cây cần đất, nước, ánh sáng, phân bón gì? | Điều kiện vận hành và nguồn lực | Vốn, nhân lực, công nghệ, hạ tầng, chi phí |
| Đất này có phù hợp với giống cây không? | Product–market fit và điều kiện môi trường | Nhu cầu, khả năng chi trả, hành vi, pháp lý |
| Có thể cải tạo đất hoặc chăm sóc để cây phát triển không? | Giáo dục thị trường, phát triển kênh, cải thiện điều kiện | Chi phí, thời gian, hiệu quả can thiệp |
| Người trồng từng trồng cây gì? Có biết xử lý khi cây bệnh không? | Founder và đội ngũ | Kết quả trước đây, khả năng thích nghi, sửa sai |
| Bón phân lúc nào, bao nhiêu, loại gì? | Cơ chế cấp vốn, phân bổ nguồn lực | Lịch giải ngân, burn rate, hiệu quả sử dụng vốn |
| Bón quá nhiều hoặc quá ít có hệ quả gì? | Dư vốn, thiếu vốn, mở rộng quá nhanh | Năng suất biên, runway, chi phí phối hợp |
| Mùa vụ nào phù hợp? Cây mất bao lâu để ra quả? | Timing, time-to-market, thời gian thu hồi vốn | Chu kỳ thị trường, độ trễ, mốc phát triển |
| Sâu bệnh, thời tiết, cây cạnh tranh có ảnh hưởng gì? | Rủi ro, cạnh tranh, phụ thuộc bên ngoài | Xác suất/kịch bản gián đoạn, chi phí thay thế |
| Cây ra bao nhiêu quả, chất lượng ra sao? | Đầu ra và giá trị tạo ra | Sản lượng, chất lượng, kết quả người dùng |
| Quả có người mua không, bán với giá nào? | Phân phối và thu hồi giá trị | Giá, chuyển đổi, doanh thu, chi phí |
| Ai sở hữu cây, ai được chia quả, khi nào? | Quyền sở hữu, hợp đồng, cơ chế lợi ích | Equity, pha loãng, phân phối dòng tiền, exit |
| Cây ra quả một lần hay nhiều mùa? | Doanh thu một lần hay lặp lại | Retention, churn, tần suất giao dịch, vòng đời |
| Cây có tự duy trì khi người trồng vắng mặt không? | Mức phụ thuộc founder, khả năng chuyển giao | Quy trình, tự động hóa, chi phí thay thế |
| Một cây có thể nhân thành một vườn không? | Scalability và nhân bản hệ thống | Chi phí biên, công suất, thời gian nhân bản |
| Điều gì xảy ra khi cây không phát triển như dự kiến? | Failure modes, kiểm toán, pivot, dừng đầu tư | Mốc kiểm chứng, chi phí thử nghiệm, giá trị còn lại |

Các câu hỏi trên là danh sách mở; các câu hỏi sau ba ý đầu của tác giả là khai triển đề xuất để Codex tiếp tục kiểm toán.

### 2.4. Giới hạn của hình ảnh ẩn dụ

- Đất không hoàn toàn tương đương thị trường: startup có thể chủ động thay đổi sản phẩm và tác động đến nhận thức, nhu cầu thị trường.
- Cây sinh trưởng theo cơ chế sinh học, startup có thể tái cấu trúc tổ hợp sản phẩm hoặc đổi hướng (pivot).
- Quả không đồng nhất với lợi nhuận, dòng tiền hoặc khoản tiền nhà đầu tư thực nhận.
- Việc cung cấp thêm nguồn lực không bảo đảm tăng trưởng; quan hệ có thể phi tuyến, có ngưỡng và hiệu ứng bất lợi.
- Các phép mapping là điểm xuất phát để đặt câu hỏi, không phải phép chứng minh nhân quả.

## 3. Mầm startup: tổ hợp hằng và biến

Ý tưởng không nhất thiết hiếm. Giá trị mới có thể đến từ việc lựa chọn, kết hợp và tổ chức những thành phần của các sản phẩm đã tồn tại, kể cả khi không có thành phần nào hoàn toàn mới.

- **Hằng:** thành phần tương đối ổn định hoặc phổ biến trong hệ quy chiếu thị trường và thời điểm đang xét; có thể là nhu cầu, cơ chế trao đổi, thói quen hoặc tính năng nền tảng.
- **Biến:** thành phần được bổ sung, biến đổi hoặc tái tổ chức để tạo sự khác biệt, nâng cao công dụng, thu hút hoặc giữ chân người dùng.
- **Cấu trúc tổ hợp:** cách các thành phần được nối, sắp xếp, tương tác và vận hành. Đây cũng là đối tượng khảo sát, không chỉ từng thành phần riêng lẻ.

Hằng và biến có tính tương đối theo thời gian, thị trường và mục tiêu. Một đặc tính khác biệt hôm nay có thể trở thành tiêu chuẩn chung ngày mai.

```text
Sản phẩm gốc A ─┐
Sản phẩm gốc B ─┼─> Lựa chọn thành phần ─> Tái tổ hợp ─> Mầm startup
Sản phẩm gốc C ─┘                              ↑
                                      Biến bổ sung (nếu có)
```

Ví dụ giả định: một ứng dụng hẹn hò có nhu cầu kết nối và tìm bạn đời làm nền; cơ chế ghép đôi, vuốt, tương tác hoặc cách tổ chức các tính năng là những biến cần khảo sát.

Cần thử nghiệm không chỉ **có/không có biến mới**, mà cả **cùng một tập hợp thành phần nhưng khác cách tổ chức**.

## 4. Thị trường: nhu cầu không phải một đại lượng bất biến

Phải khảo sát thị trường hiện tại và tương lai, nhưng không mặc định người dùng đã nhận thức đầy đủ về những gì họ cần.

Phân biệt:

- Chưa có nhu cầu tương ứng.
- Có vấn đề hoặc nhu cầu nhưng chưa nhận diện được.
- Đã nhận diện nhu cầu nhưng chưa biết giải pháp.
- Hiểu giải pháp nhưng chưa trải nghiệm.
- Trải nghiệm nhưng chưa sẵn sàng sử dụng lâu dài hoặc chi trả.
- Sử dụng, trao đổi, duy trì hoặc rời bỏ.

```mermaid
flowchart LR
    A[Tiếp nhận thông tin] --> B[Nhận diện nhu cầu / công dụng]
    B --> C[Trải nghiệm]
    C --> D[Sử dụng / Chi trả]
    D --> E[Duy trì hoặc rời bỏ]
    E -->|Phản hồi| B
    M[Marketing / Giáo dục thị trường] --> A
    M --> B
    M --> C
```

Đây là một chuỗi khảo sát khả dĩ, không phải mọi khách hàng đều đi qua tất cả các bước theo thứ tự đó.

Nếu thị trường chưa có nhu cầu biểu hiện rõ, câu hỏi không chỉ là có nên loại bỏ ý tưởng hay không, mà còn là founder có khả năng giúp khách hàng nhận diện vấn đề, hiểu công dụng, trải nghiệm giá trị và hình thành hành vi sử dụng hay không. Cần tính cả chi phí, thời gian và hiệu quả của quá trình đó.

Không đánh đồng khả năng giáo dục thị trường với khả năng chắc chắn tạo nhu cầu. Cần kiểm chứng sự thay đổi hành vi và giá trị thực tế, không chỉ lượt xem hoặc ý định tự báo cáo.

## 5. Danh mục 12 nhóm đối tượng và mapping định lượng

### Quy ước phép đo

- **Q1:** đo trực tiếp theo định nghĩa vận hành, có thể đưa vào tính toán nếu dữ liệu tồn tại.
- **Q2:** đo gián tiếp, cần proxy, rubric, thí nghiệm hoặc phương pháp suy luận.
- **Q3:** chưa thể quan sát trực tiếp ở thời điểm đánh giá, cần dự báo hoặc kịch bản.

Q1–Q3 mô tả cách đo và mức bất định, không phải điểm chất lượng. Một biến Q1 như retention vẫn có thể chưa có dữ liệu đối với startup chưa phát hành sản phẩm.

### 5.1. Startup Seed — Mầm startup

| Biến | Đo lường / đơn vị | Loại |
|---|---|---|
| Số thành phần gốc | Đếm theo ontology tính năng đã xác lập | Q1 |
| Sản phẩm tương đồng | Số sản phẩm theo tiêu chí tìm kiếm | Q1 |
| Mức tương đồng | So sánh tính năng/cơ chế; quy tắc đo rõ ràng | Q2 |
| Tính khác biệt | Kiểm thử khả năng nhận diện, lựa chọn của người dùng | Q2 |
| Giá trị gia tăng từ tổ hợp | Đối chiếu đầu ra với baseline | Q2 |
| Khả năng thu hút | Tỷ lệ dùng thử / số người đủ điều kiện tiếp cận | Q1 |
| Khả năng giữ chân | Retention theo cohort và cửa sổ thời gian | Q1 |
| Khả năng thay thế | Tỷ lệ chuyển từ giải pháp cũ sang mới | Q1/Q2 |
| Khả năng bị sao chép | Chi phí, thời gian tái tạo ước lượng | Q2/Q3 |
| Khả năng mở rộng tính năng | Chi phí, thời gian và độ phức tạp tích hợp | Q2 |

### 5.2. Market & Demand — Thị trường và nhu cầu

| Biến | Đo lường / đơn vị | Loại |
|---|---|---|
| Dân số mục tiêu | Người hoặc tổ chức | Q1/Q2 |
| Quy mô thị trường hiện tại | Tiền/năm, số giao dịch/năm | Q1/Q2 |
| Tăng trưởng thị trường | %/năm | Q1/Q2 |
| Quy mô và định hướng tương lai | Khoảng dự báo theo kịch bản | Q3 |
| Nhu cầu hiện tại / tiềm ẩn | Tỷ lệ theo khảo sát và hành vi | Q2 |
| Nhận thức được nhu cầu | % theo bài kiểm tra/khảo sát xác định | Q2 |
| Đang sử dụng sản phẩm tương đồng | % | Q1/Q2 |
| Tần suất xuất hiện nhu cầu | Lần/người/kỳ | Q2 |
| Tần suất sử dụng | Lần/người/kỳ | Q1 |
| Khả năng chi trả | Thu nhập/ngân sách phù hợp | Q1/Q2 |
| Sẵn lòng chi trả | Thử nghiệm giá, giao dịch thật | Q2 |
| Tỷ lệ chuyển đổi / duy trì | % theo cohort và mẫu số | Q1 |
| Chi phí tiếp nhận thông tin | Tiền/người tiếp cận đủ điều kiện | Q1 |
| Tỷ lệ hiểu công dụng | % theo phép kiểm tra | Q2 |
| Thay đổi nhận thức sau giáo dục | Chênh lệch trước/sau hoặc với nhóm đối chứng | Q2 |
| Chuyển từ nhận thức sang trải nghiệm | % | Q1/Q2 |
| Chuyển từ trải nghiệm sang chi trả | % | Q1 |
| Thời gian chuyển đổi | Ngày/tháng | Q1 |
| Chi phí giáo dục mỗi khách hàng | Tiền/khách hàng quy thuộc được | Q1/Q2 |

### 5.3. Capital Mechanism — Cơ chế góp vốn

| Biến | Đo lường / đơn vị |
|---|---|
| Vốn ban đầu, vốn bổ sung | Tiền theo thời điểm |
| Vốn phi tiền tệ | Công nghệ, nhân lực, tài sản, mạng lưới; định giá nếu có cơ sở |
| Số lần và thời điểm giải ngân | Lần, ngày/tháng |
| Điều kiện giải ngân | Milestone, điều khoản hợp đồng |
| Tỷ lệ sở hữu / pha loãng | % theo từng vòng |
| Quyền quản trị, biểu quyết, phủ quyết | Điều khoản cụ thể, không ép thành một điểm số |
| Cơ chế kiểm soát sử dụng vốn | Điều kiện và tần suất báo cáo |
| Cơ chế phân chia lợi ích | Tỷ lệ và thứ tự ưu tiên theo hợp đồng |
| Chi phí cơ hội vốn | %/năm hoặc kịch bản thay thế |
| Thời gian và giá trị thu hồi vốn | Tháng/năm, tiền thực nhận |
| Tỷ suất hoàn vốn / giá trị thoái vốn | Tỷ lệ, tiền, thời điểm |
| Phân bổ rủi ro | Điều khoản và mức tổn thất theo kịch bản |

Phần lớn điều khoản hiện tại là Q1 hoặc dữ liệu cấu trúc. Giá trị thoái vốn, dòng tiền và thời gian thu hồi trong tương lai là Q3, không được coi là dữ liệu đã quan sát.

### 5.4. Founder — Người trồng cây

Không suy diễn năng lực từ chức danh, bằng cấp hoặc danh tiếng. Khảo sát hành động, điều kiện, đầu ra và phần đóng góp có thể quy thuộc cho chủ thể.

| Năng lực | Dữ liệu / proxy đề xuất |
|---|---|
| Chuyên môn, nhận thức vấn đề | Sản phẩm, giải pháp, cách phân rã và giải quyết vấn đề thực tế |
| Thực thi | Tỷ lệ hoàn thành mục tiêu, chất lượng và thời gian |
| Học và tiếp nhận phản hồi | Thời gian đạt năng lực mới, thay đổi sau phản hồi |
| Quản lý | Kết quả và độ ổn định của hệ thống từng quản lý |
| Tổ chức | Phạm vi điều phối và kết quả phối hợp |
| Sử dụng nguồn lực | Đầu ra trên nguồn lực tiêu hao |
| Thích nghi | Kết quả trước/sau biến động, điều kiện so sánh |
| Truyền đạt / chuyển giao | Kết quả đào tạo, khả năng người khác tiếp nhận và thực hiện |
| Dự báo | Sai lệch dự báo–thực tế, chất lượng hiệu chỉnh |
| Sửa sai | Thời gian, chi phí và hiệu quả khắc phục |

Các dữ liệu đầu ra có thể định lượng trực tiếp; suy ngược thành năng lực là Q2. Thiếu lịch sử không đồng nghĩa năng lực bằng 0; có thể thiết kế bài kiểm tra nhỏ phù hợp.

### 5.5. Team — Đội ngũ

- Quy mô nhân sự (người), chi phí (tiền/tháng), năng suất (đầu ra/người/kỳ), tỷ lệ sai sót và nghỉ việc (%).
- Thời gian và chi phí tuyển dụng, đào tạo, chuyển giao.
- Chi phí phối hợp (giờ hoặc tiền), độ ổn định, mức phụ thuộc cá nhân.
- Tính bổ trợ năng lực và kết quả phối hợp thực tế (Q2).

Tổng năng lực từng người không nhất thiết bằng năng lực tổ hợp. Cần khảo sát đầu ra của toàn đội, không cộng điểm cá nhân một cách máy móc.

### 5.6. Production — Cơ chế sản xuất

- Chi phí nguyên liệu, chi phí sản xuất và năng lượng tiêu hao trên đơn vị sản phẩm.
- Thời gian sản xuất, công suất theo kỳ, mức sử dụng công suất.
- Tỷ lệ lỗi, hao hụt, chất lượng đầu ra, khả năng tái lập.
- Chi phí bảo trì và nâng cấp công suất.
- Tính khả thi kỹ thuật và phụ thuộc công nghệ (Q2/Q3 nếu chưa thực hiện).

### 5.7. Distribution — Cơ chế phân phối

- Số kênh, phạm vi tiếp cận, chi phí tiếp cận trên người.
- Chi phí thu hút khách hàng (CAC), tỷ lệ chuyển đổi, tăng trưởng khách hàng, tỷ lệ giới thiệu.
- Tốc độ và chi phí phân phối, vận chuyển trên đơn vị sản phẩm.
- Mức phụ thuộc từng kênh (% doanh thu hoặc % khách hàng mới).
- Chi phí và khả năng phát triển kênh thay thế.

### 5.8. Value Capture — Cơ chế thu hồi giá trị

- Giá bán, số khách hàng, tần suất giao dịch, doanh thu theo kỳ.
- Lợi nhuận gộp, chi phí biến đổi, chi phí cố định và chi phí vận hành.
- LTV (nêu rõ dựa trên doanh thu hay phần đóng góp), churn, retention.
- Dòng tiền, số dư tiền mặt, burn rate, runway.
- Giá trị tạo ra cho khách hàng: thời gian tiết kiệm, chi phí giảm, chất lượng hoặc kết quả cải thiện (tùy sản phẩm).

Phân biệt **giá trị tạo ra** với **giá trị thu hồi** và **giá trị nhà đầu tư thực nhận**. Đây là ba tầng khác nhau.

### 5.9. Ecosystem — Hệ sinh thái cạnh tranh

- Số đối thủ trực tiếp/gián tiếp, số giải pháp thay thế, thị phần, giá và tốc độ tăng trưởng đối thủ.
- Chi phí chuyển đổi sản phẩm (tiền, thời gian, công sức).
- Thời gian và chi phí sao chép, rào cản gia nhập.
- Số nhà cung cấp thay thế, tỷ lệ phụ thuộc đầu vào, phụ thuộc đối tác/nền tảng.
- Chi phí và thời gian thay thế quan hệ bị gián đoạn.

Dữ liệu lịch sử và giá niêm yết có thể là Q1; thị phần, khả năng sao chép, rào cản và dự báo cạnh tranh có thể là Q2/Q3.

### 5.10. Environment — Môi trường tồn tại

- Lạm phát, lãi suất, thu nhập, tỷ lệ phổ cập công nghệ, điều kiện địa lý và hạ tầng.
- Chi phí tuân thủ pháp lý, mức phù hợp văn hóa.
- Kịch bản thay đổi chính sách, công nghệ thay thế, biến động nhu cầu và nguồn cung.
- Tác động của các hệ thống kinh tế, chính trị, pháp lý và xã hội liên quan.

### 5.11. Stability & Scalability — Ổn định và mở rộng

Hai trục đánh giá hệ thống: **ổn định** (duy trì khả năng vận hành) và **mở rộng** (gia tăng năng lực/phạm vi vận hành).

- Runway, khả năng chịu suy giảm doanh thu hoặc tăng chi phí (% theo kịch bản).
- Tốc độ mở rộng, chi phí mở rộng, chi phí biên tăng công suất.
- Tỷ lệ quy trình chuẩn hóa và tự động hóa (cần định nghĩa mẫu số).
- Mức phụ thuộc founder, khả năng chuyển giao và thay thế chức năng.
- Thời gian và chi phí nhân bản một đơn vị hệ thống.
- Độ ổn định chất lượng khi mở rộng, điểm nghẽn và năng lực phục hồi.

Một cây ra được quả chưa chắc có khả năng tạo thành một vườn cây.

### 5.12. Timing — Trục thời gian

Thời gian vừa là một nhóm câu hỏi riêng, vừa là chiều gắn lên mọi biến khác.

- Thời điểm gia nhập thị trường, thời gian hoàn thiện sản phẩm và hình thành nhu cầu.
- Thời gian đạt hòa vốn, thu hồi vốn, hệ thống tự vận hành.
- Thời gian trước khi xuất hiện đối thủ, công nghệ lỗi thời hoặc nhu cầu thay đổi.
- Chu kỳ sử dụng sản phẩm, độ trễ giữa can thiệp và hệ quả, tốc độ tiêu hao và tái tạo nguồn lực.

Không đánh đồng thời gian đã quan sát (Q1) với thời gian dự báo (Q3).

## 6. Kiến trúc dữ liệu: có số liệu chưa và số liệu đến từ đâu?

Phân biệt loại phép đo Q với trạng thái dữ liệu D:

| Mã | Trạng thái | Hành động |
|---|---|---|
| D0 | Đã tồn tại dữ liệu quan sát | Thu thập, kiểm tra nguồn, đối chiếu |
| D1 | Chưa có nhưng có thể tạo qua thử nghiệm | Thiết kế phép đo, MVP, pilot, khảo sát |
| D2 | Chưa thể quan sát tại thời điểm này | Xây dựng kịch bản, khoảng ước lượng, ghi giả định |

**Missing không phải zero.** Không dùng giá trị 0 để thay thế dữ liệu thiếu. Cần phân biệt không áp dụng, chưa thu thập, không đo được và quan sát thực sự bằng 0.

Đề xuất cấu trúc record cho Codex (chưa phải schema đóng):

```yaml
variable_id: seed.retention_d30
entity_id: startup_001
frame: user_cohort
market: null
segment: null
observation_time: null
window: 30_days
operational_definition: null
unit: fraction
measurement_type: Q1
data_state: D1
value: null
lower_bound: null
upper_bound: null
sample_size: null
source: null
method: null
assumptions: []
dependencies: []
evidence_quality: null
status: missing
```

Bổ sung baseline, thời điểm, phạm vi, mẫu số, phương pháp và provenance để các số liệu có thể được đối chiếu. Không tự điền dữ liệu giả như dữ liệu thực tế.

## 7. Từ biến số đến thí nghiệm và quan hệ nhân quả

Nguyên tắc từ phương pháp mô hình hóa nhận thức:

```text
Định danh đối tượng → Chọn góc khảo sát → Phân rã → Đặt biến
→ Xác lập trạng thái ban đầu → Tác động → Quan sát hệ quả
→ Đối chiếu và kiểm tra phần đóng góp → Cập nhật mô hình
```

Một tính chất được gán cho đối tượng (ví dụ founder có năng lực quản lý, sản phẩm có khả năng giữ chân) không tự động trở thành dữ liệu. Phải xác lập nó thông qua hành động, điều kiện và hệ quả.

### 7.1. Kiểm thử giá trị của biến và tổ hợp

So sánh cấu hình baseline A+B+C với cấu hình A+B+C+Δ, hoặc giữ nguyên các thành phần nhưng đổi cấu trúc tổ hợp.

```text
Baseline: A + B + C      → R0
Biến thể: A + B + C + Δ  → R1
Sai khác quan sát: ΔR = R1 − R0
```

R có thể là một vector gồm retention, conversion, chất lượng, chi phí, thời gian. Không cần ép mọi đầu ra về một điểm duy nhất.

Ví dụ minh họa giả định: retention 30 ngày tăng từ 20% lên 35%, tức +15 điểm phần trăm. Chỉ quy phần tăng đó cho Δ nếu thiết kế thử nghiệm đủ cơ sở nhận diện tác động. Cần xem xét chọn mẫu, khác biệt cohort, điều kiện triển khai, độ bất định và các tác động đồng thời.

### 7.2. Kiểm thử giáo dục thị trường

- Chọn phân khúc, ghi trạng thái nhận thức và hành vi trước thử nghiệm.
- So sánh các phương thức truyền đạt / trải nghiệm với baseline phù hợp.
- Đo khả năng hiểu công dụng, tỷ lệ trải nghiệm, tỷ lệ chi trả, retention, chi phí và thời gian chuyển đổi.
- Tách hiệu ứng nhận thức ngắn hạn khỏi hành vi sử dụng bền vững.
- Không suy ra toàn bộ thị trường từ một mẫu nhỏ không đại diện.

### 7.3. Kiểm thử năng lực founder và hệ thống

Dùng một nhiệm vụ hoặc hệ thống nhỏ có đầu vào, mục tiêu, ràng buộc và tiêu chí đầu ra rõ ràng. Quan sát cách founder phân rã, tổ chức, sử dụng nguồn lực, tiếp nhận phản hồi và sửa sai. Nếu khả thi, kiểm thử khả năng chuyển giao cho người khác và khả năng hệ thống tiếp tục vận hành khi founder giảm mức can thiệp.

### 7.4. Giá trị của thông tin còn thiếu

Một đầu ra quan trọng của framework không nhất thiết là quyết định đầu tư ngay. Nó có thể là danh sách thông tin còn thiếu, thí nghiệm cần thiết, chi phí và thời gian để thu được chúng.

Nhà đầu tư có thể dùng một phần nguồn lực để kiểm chứng mầm trước khi cấp vốn lớn hơn. Cơ chế giải ngân theo giai đoạn có thể liên kết với kết quả kiểm chứng, thay vì dựa hoàn toàn trên lời trình bày ý tưởng.

## 8. Bản đồ quan hệ khả dĩ (chưa kiểm chứng)

```mermaid
flowchart TD
    I[Nhà đầu tư] --> K[Cơ chế góp vốn]
    K --> R[Nguồn lực khả dụng]
    S[Mầm startup: hằng + biến + cấu trúc] --> P[Hệ thống sản xuất]
    F[Founder / Team] --> P
    R --> P
    R --> D[Phân phối / Giáo dục thị trường]
    P --> O[Sản phẩm / Giá trị tạo ra]
    O --> D
    M[Thị trường / Nhu cầu] --> D
    D --> U[Trải nghiệm và sử dụng]
    U --> V[Giá trị thu hồi]
    U -->|Feedback| S
    U -->|Feedback| F
    V -->|Tái đầu tư| R
    V -->|Theo cơ chế phân chia| I
    E[Môi trường / Cạnh tranh / Thời gian] --> M
    E --> P
    E --> D
    R --> Z[Ổn định và mở rộng]
    V --> Z
    Z --> P
    Z --> D
```

Các mũi tên là quan hệ giả thuyết để khai triển, không phải ước lượng nhân quả. Khi có vòng phản hồi, phải biểu diễn theo thời gian hoặc cơ chế cập nhật trạng thái; không ép đồ thị có chu trình thành DAG tĩnh mà không giải thích.

Ví dụ quan hệ cần đào sâu: vốn → năng lực sản xuất → chất lượng/công suất → hành vi sử dụng → thu hồi giá trị → tái đầu tư; giáo dục thị trường → nhận diện công dụng → trải nghiệm → nhu cầu biểu hiện; quy mô đội ngũ → công suất và chi phí phối hợp (có thể tác động khác chiều).

## 9. Các phép tính cục bộ có thể triển khai trước

Đây là đề xuất kỹ thuật để Codex thử nghiệm, không phải công thức đánh giá tổng hợp được tác giả chốt. Chỉ thực hiện khi định nghĩa biến và đơn vị phù hợp với mô hình kinh doanh cụ thể.

| Phép tính | Công thức / điều kiện |
|---|---|
| Tỷ lệ chuyển đổi | Số đối tượng chuyển đổi / số đối tượng đủ điều kiện ở bước trước |
| Retention tại t | Số thành viên cohort ban đầu đáp ứng tiêu chí hoạt động tại t / số thành viên cohort ban đầu đủ điều kiện theo dõi |
| CAC | Chi phí acquisition quy thuộc được / số khách hàng mới tương ứng |
| Chi phí giáo dục mỗi khách hàng | Chi phí giáo dục quy thuộc được / số khách hàng mới từ quá trình đó; tránh cộng trùng CAC |
| Doanh thu giao dịch | Tổng số giao dịch × giá bình quân phù hợp, hoặc tổng theo từng phân khúc/sản phẩm |
| Contribution margin | Doanh thu − chi phí biến đổi liên quan |
| Runway đơn giản | Tiền mặt khả dụng / net cash burn mỗi kỳ, nếu burn dương và tương đối ổn định |
| ROI thực hiện của nhà đầu tư | (Tổng tiền thực nhận − tổng tiền đầu tư) / tổng tiền đầu tư; chưa xét giá trị thời gian |
| MOIC thực hiện | Tổng tiền thực nhận / tổng tiền đầu tư |

Với các dòng tiền nhiều kỳ, sử dụng lịch dòng tiền và mô hình chiết khấu/IRR thích hợp nếu cần. Không dùng các tỷ số khi mẫu số bằng 0 hoặc không phù hợp; không gộp định giá trên giấy với tiền thực nhận nếu chưa ghi rõ.

**Chưa xây dựng công thức tổng hợp P.** Công thức N × D × F × (V−C) từng xuất hiện trong một lượt brainstorming trước khi tác giả xác lập phương pháp và phạm vi; không coi nó là công thức đã được phê duyệt. Có thể xem nó như một phép tính contribution potential cục bộ nếu giả định đầy đủ, không phải thước đo toàn bộ tiềm năng startup.

## 10. Hướng bàn giao cho Codex

### 10.1. Trình tự triển khai đề xuất

1. Tạo ontology / registry của đối tượng, biến, đơn vị, điều kiện, thời gian và quan hệ.
2. Xây dựng module đặt câu hỏi trong hệ ẩn dụ và mapping ngược; giữ dấu vết từ câu hỏi đến biến, giả thuyết và phép đo. Cho phép mở rộng ẩn dụ mà không ép tương ứng.
3. Chuẩn hóa 12 nhóm khảo sát, kiểm tra biến trùng lặp, phụ thuộc, biến phái sinh và mẫu số.
4. Phân biệt dữ liệu Q1/Q2/Q3 và D0/D1/D2, cung cấp trạng thái missing và provenance.
5. Thiết kế engine nhập dữ liệu, báo cáo dữ liệu thiếu và đề xuất thí nghiệm theo từng biến.
6. Triển khai phép tính cục bộ có kiểm tra đơn vị, ràng buộc, missing values và test cases.
7. Biểu diễn quan hệ nhân quả dưới dạng giả thuyết có điều kiện; cho phép kịch bản, độ trễ, phản hồi và cập nhật theo thời gian.
8. Tách ba đầu ra: tiềm năng mầm, khả năng sinh trưởng, tiềm năng thu hoạch của nhà đầu tư. Có thể phân tiếp sinh trưởng thành khả năng hiện thực hóa và ổn định/mở rộng.
9. Dùng dữ liệu tổng hợp được đánh dấu rõ để test engine; sau đó chọn trường hợp lịch sử hoặc startup thật có dữ liệu phù hợp để kiểm chứng.
10. Chỉ sau khi đã khảo sát cơ chế và dữ liệu mới nghiên cứu khả năng tổng hợp, trọng số, hiệu chỉnh, phân tích độ nhạy và so sánh với framework VC hiện có.

### 10.2. Đầu ra tối thiểu của prototype

- Bản đồ 12 nhóm và registry biến có thể mở rộng.
- Mapping giữa hệ ẩn dụ và hệ đích, có trường ghi giới hạn tương ứng.
- Hồ sơ startup và nhà đầu tư với dữ liệu thực, giả định và dự báo tách biệt.
- Đồ thị quan hệ và khả năng bật/tắt các giả thuyết.
- Danh sách dữ liệu thiếu, phép đo/thí nghiệm đề xuất, chi phí và thời gian ước lượng nếu có cơ sở.
- Báo cáo các chỉ số cục bộ, kịch bản và bất định; không xuất một điểm tổng hợp giả chính xác.
- Kiểm thử tự động cho các phép tính, mẫu số bằng 0, thiếu dữ liệu, pha loãng, dòng tiền nhiều kỳ và tính nhất quán đơn vị.

### 10.3. Những điều không được tự ý làm

- Không gán trọng số tùy tiện, không mặc định số biến nhiều hơn đồng nghĩa mô hình tốt hơn.
- Không dùng LLM tự cho điểm founder hoặc thị trường rồi coi điểm đó là số liệu quan sát.
- Không khẳng định nhân quả từ tương quan, trước–sau không kiểm soát hoặc phép ẩn dụ.
- Không giả định người dùng đã biết nhu cầu của họ, cũng không giả định marketing chắc chắn tạo được nhu cầu.
- Không đánh đồng giá trị sản phẩm, doanh thu, lợi nhuận, định giá và lợi ích nhà đầu tư.
- Không tự động coi mọi khoản vốn như nhau hoặc mọi mô hình kinh doanh có cùng đơn vị giao dịch.
- Không biến danh mục này thành một công thức đóng trước khi có lý do và dữ liệu.

## 11. Các câu hỏi mở

- Chọn hệ quy chiếu thị trường và cách định nghĩa hằng/biến ở độ phân giải nào?
- Đo phần giá trị đến từ từng thành phần và từ cấu trúc tổ hợp ra sao?
- Làm thế nào phân biệt nhu cầu tiềm ẩn với nhu cầu được hình thành sau trải nghiệm?
- Đánh giá năng lực founder khi chưa có lịch sử thực thi thế nào, với chi phí kiểm chứng thấp?
- Các nhóm biến nào là nguyên nhân, trung gian, hệ quả hoặc biến phái sinh trong từng kịch bản?
- Tương tác phi tuyến và độ trễ giữa vốn, nhu cầu, công suất và tăng trưởng được biểu diễn ra sao?
- Cơ chế góp vốn nào phù hợp với trạng thái của startup và mục tiêu riêng của nhà đầu tư?
- Khi nào việc thu thêm thông tin có giá trị hơn việc giải ngân ngay hoặc từ chối đầu tư?
- Có thể xây dựng công thức tiêu chuẩn chung đến tầng nào trước khi cần phân nhánh theo ngành, mô hình kinh doanh, giai đoạn và loại nhà đầu tư?

---

## 12. Chốt trạng thái bàn giao

Bản đồ hiện tại xuất phát từ hình ảnh nhà đầu tư cung cấp nguồn lực cho người trồng cây và chia sẻ thành quả; từ đó phân rã mầm lai ghép, hằng–biến, thị trường và hình thành nhu cầu, cơ chế góp vốn, cùng chín nhóm khảo sát bổ sung. Tiếp theo là mapping các nhóm sang phép đo trực tiếp, gián tiếp hoặc dự báo, và phân biệt dữ liệu đã có với dữ liệu cần tạo ra.

Các sơ đồ, schema dữ liệu, phép tính cục bộ và kế hoạch prototype là đề xuất khai triển cho Codex, không phải kết quả đã được kiểm chứng hoặc quyết định thiết kế cuối cùng. Chưa có dữ liệu thực nghiệm, chưa đối chiếu đầy đủ với các mô hình VC hiện có, chưa xác lập trọng số hay công thức tổng hợp.

**Điểm neo phương pháp: đặt câu hỏi về cách một đối tượng tồn tại, tương tác và biến đổi trong hệ quy chiếu ẩn dụ; mapping ngược về hệ quy chiếu đích, thiết lập quan hệ có điều kiện, rồi kiểm chứng bằng dữ liệu.**
