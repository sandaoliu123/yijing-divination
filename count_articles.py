#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
墨问平台文章统计脚本
用于统计用户2026年在墨问平台发布的文章数量
"""

import requests
import json
from datetime import datetime

# 墨问平台API基础URL（需要根据实际API文档调整）
BASE_URL = "https://api.mowen.cn"

# 用户认证信息（需要用户提供）
API_KEY = "your_api_key_here"
USER_ID = "your_user_id_here"

def get_articles_list(page=1, page_size=50):
    """
    获取用户文章列表
    :param page: 页码
    :param page_size: 每页数量
    :return: 文章列表
    """
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    params = {
        "user_id": USER_ID,
        "page": page,
        "page_size": page_size
    }
    
    try:
        # 这里的API端点需要根据墨问平台的实际API文档调整
        response = requests.get(f"{BASE_URL}/articles", headers=headers, params=params)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"获取文章列表失败: {e}")
        return {"data": [], "total": 0}

def count_2026_articles():
    """
    统计2026年发布的文章数量
    :return: 文章数量
    """
    print("开始统计2026年在墨问平台发布的文章数量...")
    
    all_articles = []
    page = 1
    page_size = 50
    has_more = True
    
    while has_more:
        print(f"获取第 {page} 页文章...")
        result = get_articles_list(page, page_size)
        
        # 提取文章数据（需要根据实际API响应结构调整）
        articles = result.get("data", [])
        all_articles.extend(articles)
        
        # 检查是否还有更多页（需要根据实际API响应结构调整）
        total = result.get("total", 0)
        has_more = len(all_articles) < total
        page += 1
    
    # 统计2026年发布的文章
    count = 0
    for article in all_articles:
        # 获取文章发布时间（需要根据实际API响应结构调整）
        publish_time = article.get("created_at", "")
        
        try:
            # 解析时间字符串
            if isinstance(publish_time, str):
                # 处理不同格式的时间字符串
                if publish_time.isdigit():
                    # 时间戳格式
                    publish_date = datetime.fromtimestamp(int(publish_time))
                else:
                    # ISO格式或其他格式
                    publish_date = datetime.fromisoformat(publish_time.replace('Z', '+00:00'))
            elif isinstance(publish_time, int):
                # 时间戳格式
                publish_date = datetime.fromtimestamp(publish_time)
            else:
                continue
            
            # 检查是否是2026年
            if publish_date.year == 2026:
                count += 1
        except Exception as e:
            print(f"解析时间失败: {e}")
            continue
    
    print(f"\n统计完成！2026年在墨问平台发布的文章数量为: {count}")
    return count

def main():
    """
    主函数
    """
    # 提示用户输入API密钥和用户ID
    global API_KEY, USER_ID
    
    API_KEY = input("请输入墨问平台的API密钥: ")
    USER_ID = input("请输入墨问平台的用户ID: ")
    
    if not API_KEY or not USER_ID:
        print("API密钥和用户ID不能为空！")
        return
    
    count_2026_articles()

if __name__ == "__main__":
    main()
