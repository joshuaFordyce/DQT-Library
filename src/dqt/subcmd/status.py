from trino.dbapi import TrinoConnection
from typing import Optional

# Status of the Trino cluster
def get_trino_status(conn: TrinoConnection) -> Optional[str]:
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT 1")
    
            if cursor.fetchone() is None:
                return "Trino connection is not available."
    
       
            cursor.execute("""
                SELECT
                    jvm_memory."used" AS heap_memory_used_bytes,
                    jvm_threads."ThreadCount" AS jvm_thread_count,
                    cluster_nodes."ActiveCount" AS active_trino_nodes,
                    cluster_memory."FreeDistributedBytes" AS cluster_free_memory_bytes,
                    query_manager."RunningQueries" AS active_queries,
                    query_manager."FiveMinute.Count" AS queries_started_last_5min,
                    task_manager."InputDataSize.FiveMinute.Count" AS input_data_bytes_last_5min
                FROM
                    jmx.current."java.lang:type=Memory" AS jvm_memory,
                    jmx.current."java.lang:type=Threading" AS jvm_threads,
                    jmx.current."trino.failuredetector:name=HeartbeatFailureDetector" AS cluster_nodes,
                    jmx.current."trino.memory:name=ClusterMemoryPool,type=general" AS cluster_memory,
                    jmx.current."trino.execution:name=QueryManager" AS query_manager,
                    jmx.current."trino.execution:name=SqlTaskManager" AS task_manager;
            """)
            status = cursor.fetchone()
            columns = [desc[0] for desc in cursor.description]
        
        if status:
            status_dict = dict(zip(columns, status))
            return ",".join([f"{key}: {value}" for key, value in status_dict.items()])
    except Exception as e:
        return "Trino connection is unavailable: " + str(e)
    return None
         
    
    

    

def get_spark_status(spark_session) -> Optional[str]:
    try:
        status = spark_session.sparkContext.statusTracker().getExecutorInfos()
        if not status:
            return "Spark connection is not available."
        return f"Spark executors: {len(status)}"
    except Exception as e:
        return "Spark connection is unavailable: " + str(e)


