import json
from tqdm import tqdm
def featureword_extraction():
    data_path = 'data/AI.txt'
    algorithms = []  # 算法
    proposers = [] # 提出者
    proposal_times = [] #提出时间
    courses = []  # 课程
    effects = []  # 作用
    applications = []  # 应用领域
    common_names =[]
    for data in tqdm(open(data_path)):  # 打开数据,并返回迭代器 遍历每一行json字符串
        algorithm_dict = {}
        data_json = json.loads(data)  # 解析json字符串  提取一条算法信息
        algorithm = data_json['name']  # 提取算法中文名称
        algorithm_dict['name'] = algorithm
        algorithms.append(algorithm)         
        if 'proposer' in data_json:  
            proposers  += data_json['proposer']       
        if 'proposal_time' in data_json:  
            proposal_times  += data_json['proposal_time']    
        if 'course' in data_json:  
            courses  += data_json['course']         
        if 'effect' in data_json:  
            effects  += data_json['effect']         
        if 'application' in data_json: 
            applications  += data_json['application']  
        if 'common_name' in data_json:                # ******添加提取“common_name”特征词的代码******
            common_names  += data_json['common_name']  # ******添加提取“common_name”特征词的代码******
    return set(algorithms),set(proposers),set(proposal_times),set(courses),set(effects),set(applications),set(common_names) # ******修改
def write_txt(output_path,featurewords):  
    f=open(output_path,"w")
    f.truncate() #先清空文件内容
    for line in featurewords:
        f.write(line+'\n')
    f.close()

if __name__ == '__main__':
    algorithms,proposers,proposal_times,courses,effects,applications,common_names=featureword_extraction() # ******修改******
    write_txt('dict/algorithm.txt',algorithms)
    write_txt('dict/proposer.txt',proposers)
    write_txt('dict/proposal_time.txt',proposal_times)
    write_txt('dict/effect.txt',effects)
    write_txt('dict/course.txt',courses)
    write_txt('dict/application.txt',applications)
    write_txt('dict/common_name.txt',common_names) # ******添加保存“common_name”特征词的代码******