import json

def lambda_handler(event, context):
    """
    簡単なLambda関数の例
    """
    
    # イベントデータから名前を取得（デフォルトは "World"）
    name = event.get('name', 'World')
    
    # レスポンスメッセージを作成
    message = f"Hello, {name}! This is a Lambda function running in a Docker container."
    
    # Lambda関数のレスポンス
    return {
        'statusCode': 200,
        'headers': {
            'Content-Type': 'application/json'
        },
        'body': json.dumps({
            'message': message,
            'event_received': event,
            'container_info': 'Running on AWS Lambda with Docker!'
        }, ensure_ascii=False, indent=2)
    }