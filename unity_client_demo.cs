using UnityEngine;
using System.Collections;
using UnityEngine.Networking;

public class UnityClientDemo : MonoBehaviour
{
    // 后端服务器地址
    private string serverUrl = "http://127.0.0.1:5000/api/generate_story";

    // 调用：玩家选择行为后触发
    public void GetGameStory(string playerAction)
    {
        StartCoroutine(RequestStoryCoroutine(playerAction));
    }

    IEnumerator RequestStoryCoroutine(string action)
    {
        // 构造请求JSON
        string jsonData = JsonUtility.ToJson(new ReqData { player_action = action });
        byte[] postData = System.Text.Encoding.UTF8.GetBytes(jsonData);

        using (UnityWebRequest req = UnityWebRequest.Post(serverUrl, "POST"))
        {
            req.uploadHandler = new UploadHandlerRaw(postData);
            req.SetRequestHeader("Content-Type", "application/json");
            yield return req.SendWebRequest();

            if (req.result == UnityWebRequest.Result.Success)
            {
                string resText = req.downloadHandler.text;
                Debug.Log("收到AI剧情：" + resText);
                // 解析JSON，把剧情显示在游戏UI弹窗、对话框
                ShowStoryToUI(resText);
            }
            else
            {
                Debug.LogError("请求剧情失败：" + req.error);
            }
        }
    }

    // 简单展示剧情到UI
    void ShowStoryToUI(string json)
    {
        // 自行解析JSON，赋值给UGUI Text文本即可
    }

    [System.Serializable]
    public class ReqData
    {
        public string player_action;
    }
}