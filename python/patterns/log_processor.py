"""
Imagine a stream of log entries where each entry has a timestamp (in seconds, as an integer) and a message string. You want to decide whether each incoming message should be allowed or suppressed:

A message can be allowed if it has never been seen before, OR if it was last allowed at least 10 seconds earlier (current_timestamp - last_allowed_timestamp >= 10).

Otherwise, suppress it—and do not update its last-allowed timestamp when suppressed.

"""
from collections import deque

class LogProcessor:

    def __init__(self):
        self.log_queue = deque()
        self.message_dict = {}
        self.ts_threshold = 10

    def __clean_up__(self, current_ts):
        print("Cleaning up the Queue for old log entries........\n")

        print(f"Log queue before emptying: {self.log_queue}")   
        print(f"dictionary before emptying: {self.message_dict}")   
        #queue emptying from the front for old messages whose ts is older than 10 sec 
        while self.log_queue:

            peek = self.log_queue[0]  
            
            if (current_ts - peek[0]) >= self.ts_threshold: # older message at the top of the queue
                # check if the message in dictionary has updated ts  before popping

                if (current_ts - self.message_dict.get(peek[1])) >=10: # delete from dictionary  
                    self.message_dict.pop(peek[1])

                self.log_queue.popleft()
            else:
                break    


        print(f"Log queue after emptying: {self.log_queue}")    
        print(f"dictionary after emptying: {self.message_dict}")       

    def log_allowed(self, log) -> bool:
        
        current_ts, msg  = log
        last_allowed_ts = self.message_dict.get(msg)
                    
        return (current_ts - last_allowed_ts) >= self.ts_threshold


    def process_logs(self, log) -> bool:
        
        log_processed = False

        current_ts, msg  = log

        self.__clean_up__(current_ts)

        print(f"\nProcessing Current log: {log}")

        if msg in self.message_dict: # msg already in the dictionary 
            
            if self.log_allowed(log):  # update the ts for existing message
                self.message_dict[msg] = current_ts
                print("after updating the ts for existing message")
                self.log_queue.append(log)
                log_processed = True

        else:
            self.log_queue.append(log)
            self.message_dict[msg] = current_ts # key = message , value = last_allowed_timestamp
            log_processed = True


        return log_processed
    


def main():
    print("I am the Log Processor")

    log_entries = [(5, "disk full"),
                    (10, "disk full"),
                    (15, "disk full"),
                    (16, "network timeout"), 
                    (16, "index error"),
                    (20, "index error"),
                    (22, "network timeout"),
                    (26, "disk full"),
                    ]

    # log_entries = []

    log_processor = LogProcessor()


    for log in log_entries:
        log_processor.process_logs(log)



if __name__ == "__main__":
    main()