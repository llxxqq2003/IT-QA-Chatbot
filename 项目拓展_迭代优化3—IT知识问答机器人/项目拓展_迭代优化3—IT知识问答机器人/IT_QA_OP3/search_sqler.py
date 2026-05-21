from py2neo import Graph
class AnswerSearcher:
    def __init__(self):
        self.g = Graph(
           host="0.0.0.0",#neo4j服务器地址
           http_port=7474,#端口
           user="neo4j",#用户名
           password="123456")#密码
        self.num_limit = 40#返回多个项时限制的最多项数
       
       
    '''根据对应的qustion_type，调用相应的回复模板'''
    def answer_prettify(self, question_type, answers):
        final_answer = []
        if not answers:#没有查询结果 返回空串
            return ''
                                  
        if question_type == 'algorithm_shortcoming':
            desc = [i['m.shortcoming'] for i in answers]
            subject = answers[0]['m.name']       
            final_answer = '{0}的缺点是：{1}'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))
                
        elif question_type == 'algorithm_advantage':
            desc = [i['m.advantage'] for i in answers]
            subject = answers[0]['m.name']
            final_answer = '{0}的优点是：{1}'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))
                   
        elif question_type == 'algorithm_principle':
            desc = [i['m.principle'] for i in answers]
            subject = answers[0]['m.name']
            final_answer = '{0}的原理是：{1}'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))            
                 
        elif question_type == 'algorithm_proposer':
            desc = [i['n.name'] for i in answers]
            subject = answers[0]['m.name']
            final_answer = '{0}的提出者是：{1}'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))
           
        elif question_type == 'algorithm_proposal_time':
            desc = [i['n.name'] for i in answers]
            subject = answers[0]['m.name']
            final_answer = '{0}的提出时间是：{1}'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))
                  
        elif question_type == 'algorithm_course':
            desc = [i['n.name'] for i in answers]
            subject = answers[0]['m.name']
            final_answer = '{0}所属的课程有：{1}'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))            
           
        elif question_type == 'algorithm_effect':
            desc = [i['n.name'] for i in answers]
            subject = answers[0]['m.name']
            final_answer = '{0}的作用是：{1}'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))
           
        elif question_type == 'algorithm_application':
            desc = [i['n.name'] for i in answers]
            subject = answers[0]['m.name']
            final_answer = '{0}的应用领域有：{1}'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))                 
       
        elif question_type == 'common_name_shortcoming': # ******通过common_name查询算法缺点******   
            desc = [i['m.shortcoming'] for i in answers]
            subject = answers[0]['m.name']       
            final_answer = '{0}的缺点是：{1}'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))
           
        elif question_type == 'common_name_advantage':   # ******通过common_name查询算法优点******   
            desc = [i['m.advantage'] for i in answers]
            subject = answers[0]['m.name']
            final_answer = '{0}的优点是：{1}'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))
            
        elif question_type == 'common_name_principle':  # ******通过common_name查询算法原理******  
            desc = [i['m.principle'] for i in answers]
            subject = answers[0]['m.name']
            final_answer = '{0}的原理是：{1}'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))     
           
        elif question_type == 'common_name_proposer': # ******通过common_name查询算法提出者******       
            desc = [i['n.name'] for i in answers]
            subject = answers[0]['m.name']
            final_answer = '{0}的提出者是：{1}'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))
           
        elif question_type == 'common_name_proposal_time': # ******通过common_name查询算法提出时间******     
            desc = [i['n.name'] for i in answers]
            subject = answers[0]['m.name']
            final_answer = '{0}的提出时间是：{1}'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))
                  
        elif question_type == 'common_name_course': # ******通过common_name查询算法所属课程******      
            desc = [i['n.name'] for i in answers]
            subject = answers[0]['m.name']
            final_answer = '{0}所属的课程有：{1}'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))            
           
        elif question_type == 'common_name_effect': # ******通过common_name查询算法作用****** 
            desc = [i['n.name'] for i in answers]
            subject = answers[0]['m.name']
            final_answer = '{0}的作用是：{1}'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))
           
        elif question_type == 'common_name_application':  # ******通过common_name查询算法应用领域******  
            desc = [i['n.name'] for i in answers]
            subject = answers[0]['m.name']
            final_answer = '{0}的应用领域有：{1}'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))  
           
        elif question_type == 'common_name_algorithm':   # ******通过common_name查询算法名称****** 
            desc = [i['m.name'] for i in answers]
            final_answer = '它的中文名称是：{0}'.format(desc[0]) 
       
        # ******已知提出者查询算法******                 
        elif question_type == 'proposer_algorithm':
            desc = [i['m.name'] for i in answers]
            subject = answers[0]['n.name']
            final_answer = '{0}提出了：{1}'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))            
       
        # ******已知提出时间查询算法******                 
        elif question_type == 'proposal_time_algorithm':
            desc = [i['m.name'] for i in answers]
            subject = answers[0]['n.name']
            final_answer = '{0}有{1}等算法问世'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))            
       
        # ******查询课程中包含哪些算法******                 
        elif question_type == 'course_algorithm':
            desc = [i['m.name'] for i in answers]
            subject = answers[0]['n.name']
            final_answer = '{0}课程中包含{1}等算法'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))            
       
        # ******已知应用领域查询算法******                             
        elif question_type == 'application_algorithm':
            desc = [i['m.name'] for i in answers]
            subject = answers[0]['n.name']
            final_answer = '在{0}领域中需要学习{1}等算法'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))  
       
        # ******已知作用查询算法******                 
        elif question_type == 'effect_algorithm':
            desc = [i['m.name'] for i in answers]
            subject = answers[0]['n.name']    
            final_answer = '{0}算法有：{1}'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))   
            
            
        elif question_type == 'algorithm_relation':
            desc = [i['r.name'] for i in answers]
            subject = answers[0]['m.name']  
            final_answer = '它们的联系是：{1}'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))
           
        elif question_type == 'algorithm_difference':
            desc = [i['r.name'] for i in answers]
            subject = answers[0]['m.name']    
            final_answer = '它们的区别是：{1}'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))
           
           
        elif question_type == 'common_name_relation':
            desc = [i['r.name'] for i in answers]
            subject = answers[0]['m.name']  
            final_answer = '它们的联系是：{1}'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))
           
        elif question_type == 'common_name_difference':
            desc = [i['r.name'] for i in answers]
            subject = answers[0]['m.name']    
            final_answer = '它们的区别是：{1}'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))
           
           
        elif question_type == 'algorithm_common_name_relation':
            desc = [i['r.name'] for i in answers]
            subject = answers[0]['m.name']  
            final_answer = '它们的联系是：{1}'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))
           
        elif question_type == 'algorithm_common_name_difference':
            desc = [i['r.name'] for i in answers]
            subject = answers[0]['m.name']    
            final_answer = '它们的区别是：{1}'.format(subject, '；'.join(list(set(desc))[:self.num_limit]))  
                                 
        return final_answer

    '''执行cypher查询，并返回相应结果'''
    def search_main(self, sqls):
        final_answers = []
        for sql_ in sqls:#遍历每一个查询
            question_type = sql_['question_type']#获取问题类型          
            queries = sql_['sql']#获取对应的cypher查询语句          
            answers = []
            for query in queries:#遍历每一条查询语句
                ress = self.g.run(query).data()#执行查询
                answers += ress
            final_answer = self.answer_prettify(question_type, answers)#将查询返回结果组织成语句
            if final_answer:
                final_answers.append(final_answer)#所有语句加入列表
        return final_answers#返回所以语句

if __name__ == '__main__':
    searcher = AnswerSearcher()
    res_sql=[{'question_type': 'algorithm_common_name_difference', 'sql': ["MATCH (m:Algorithm)-[r:with_difference]->(n:Algorithm) where m.name = '支持向量机' and 'lr'in n.common_name return m.name, r.name, n.name", "MATCH (m:Algorithm)-[r:with_difference]->(n:Algorithm) where 'lr'in m.common_name and n.name = '支持向量机' return m.name, r.name, n.name"]}]
    final_answers = searcher.search_main(res_sql)
    print(final_answers)