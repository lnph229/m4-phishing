
async function checkEmail() {

    const title = document.getElementById("title").value.trim();
    const content = document.getElementById("content").value.trim();

    const button = document.getElementById("checkButton");
    const result = document.getElementById("result");
    const error = document.getElementById("errorMessage");

    if (!title || !content) {
        error.textContent = "Vui lòng nhập đầy đủ tiêu đề và nội dung email.";
        error.classList.remove("hidden");
        result.classList.add("hidden");
        return;
    }

    button.disabled = true;
    button.textContent = "Đang phân tích...";

    error.classList.add("hidden");
    result.classList.add("hidden");

    try {

        const response = await fetch("/api/check", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                title: title,
                content: content
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.message || "Không thể kiểm tra email.");
        }

        const resultTitle = document.getElementById("resultTitle");
        const description = document.getElementById("resultDescription");
        const confidence = document.getElementById("confidence");
        const indicatorSection = document.getElementById("indicatorSection");
        const indicatorList = document.getElementById("indicatorList");

        result.classList.remove("hidden", "phishing", "normal");

        indicatorList.replaceChildren();

        if (data.prediction === "lua_dao") {

            result.classList.add("phishing");

            resultTitle.textContent = "⚠ CẢNH BÁO EMAIL LỪA ĐẢO";

            description.textContent =
                "Email có dấu hiệu lừa đảo. Bạn nên thận trọng và không cung cấp thông tin cá nhân hoặc thực hiện giao dịch theo yêu cầu trong email.";

        } else {

            result.classList.add("normal");

            resultTitle.textContent = "✓ EMAIL THÔNG THƯỜNG";

            description.textContent =
                "Mô hình phân loại email này là email thông thường. Tuy nhiên, kết quả không đảm bảo email an toàn tuyệt đối.";
        }

        if (data.confidence !== null) {
            confidence.textContent =
                "Độ tin cậy dự đoán: " +
                (data.confidence * 100).toFixed(2) + "%";
        } else {
            confidence.textContent = "";
        }

        if (data.prediction === "lua_dao") {

            indicatorSection.classList.remove("hidden");

            if (data.indicators.length === 0) {
                const item = document.createElement("li");
                item.textContent =
                    "Chưa trích xuất được dấu hiệu theo bộ quy tắc hiện tại.";
                indicatorList.appendChild(item);
            }

            data.indicators.slice(0, 3).forEach(reason => {
                const item = document.createElement("li");
                item.textContent = reason;
                indicatorList.appendChild(item);
            });

        } else {

            indicatorSection.classList.add("hidden");
        }

    } catch (err) {

        error.textContent = err.message;
        error.classList.remove("hidden");

    } finally {

        button.disabled = false;
        button.textContent = "Kiểm tra email";
    }
}
