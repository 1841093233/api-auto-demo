def assert_status_code(response, expected):
    assert response.status_code == expected, (
        f"状态码不符，期望 {expected}，实际 {response.status_code}，"
        f"响应：{response.text[:300]}"
    )


def assert_json_field(response, field, expected):
    data = response.json()
    assert field in data, f"响应中缺少字段 {field}，实际：{data}"
    assert data[field] == expected, (
        f"字段 {field} 不符，期望 {expected}，实际 {data[field]}"
    )